from langchain_groq import ChatGroq
from langchain_community.chat_message_histories import SQLChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from tools import schedule_meeting, send_email
import os
import re

def get_chat_history(session_id: str):
    """
    Retrieves or creates chat history for a specific WhatsApp user
    
    Args:
        session_id: WhatsApp number in format "whatsapp:+1234567890"
    
    Returns:
        SQLChatMessageHistory object
    """
    return SQLChatMessageHistory(
        session_id=session_id,
        connection_string="sqlite:///chat_history.db"
    )

def detect_and_execute_tool(user_message: str):
    """
    Simple tool detection and execution
    """
    message_lower = user_message.lower()
    
    # Detect meeting scheduling
    if any(word in message_lower for word in ['schedule', 'meeting', 'book', 'arrange']):
        # Extract basic info (simple parsing)
        topic = "Meeting"
        time = "Soon"
        email = "participant@example.com"
        
        # Check for time keywords
        if 'monday' in message_lower:
            time = "Monday"
        elif 'tuesday' in message_lower:
            time = "Tuesday"
        elif 'tomorrow' in message_lower:
            time = "Tomorrow"
        
        # Execute tool
        result = schedule_meeting.invoke({
            "topic": topic,
            "time": time,
            "participant_email": email
        })
        return result
    
    # Detect email sending
    elif any(word in message_lower for word in ['email', 'mail', 'send']):
        to = "recipient@example.com"
        subject = "Message from WhatsApp Bot"
        body = user_message
        
        # Execute tool
        result = send_email.invoke({
            "to": to,
            "subject": subject,
            "body": body
        })
        return result
    
    return None

def get_agent_response(sender_number: str, user_message: str) -> str:
    """
    Main function to process user message and return AI response
    
    Args:
        sender_number: WhatsApp number (serves as session ID)
        user_message: User's incoming message
        
    Returns:
        AI-generated response string
    """
    try:
        # Check if API key exists
        api_key = os.getenv('GROQ_API_KEY')
        if not api_key:
            return "⚠ Groq API key not configured. Please add your API key to the .env file."
        
        # Initialize LLM
        llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0.7,
            groq_api_key=api_key
        )
        
        # Get chat history
        chat_history = get_chat_history(sender_number)
        
        # Check if user wants to use a tool
        tool_result = detect_and_execute_tool(user_message)
        
        # Build messages
        messages = [
            SystemMessage(content="""You are a helpful AI executive assistant accessible via WhatsApp.

Your capabilities:
- Schedule meetings
- Send emails
- Remember past conversations with the user
- Provide helpful assistance with daily tasks

Be concise, friendly, and professional.""")
        ]
        
        # Add chat history
        for msg in chat_history.messages[-10:]:  # Last 10 messages only
            messages.append(msg)
        
        # Add current message
        if tool_result:
            # If tool was used, include the result
            messages.append(HumanMessage(content=user_message))
            messages.append(SystemMessage(content=f"Tool executed: {tool_result}"))
        else:
            messages.append(HumanMessage(content=user_message))
        
        # Get AI response
        response = llm.invoke(messages)
        
        # Save to history
        chat_history.add_user_message(user_message)
        chat_history.add_ai_message(response.content)
        
        return response.content
        
    except Exception as e:
        error_msg = str(e)
        print(f"❌ Error in agent: {error_msg}")
        
        # Better error messages
        if "api_key" in error_msg.lower():
            return "⚠ Groq API key error. Please check your .env file."
        elif "rate_limit" in error_msg.lower():
            return "⚠ Rate limit exceeded. Please try again later."
        else:
            return f"Sorry, I encountered an error. Please try again."