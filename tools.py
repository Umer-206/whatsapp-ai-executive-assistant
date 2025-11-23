from langchain.tools import tool
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

@tool
def schedule_meeting(topic: str, time: str, participant_email: str) -> str:
    """
    Schedules a meeting with the given topic, time, and participant email.
    
    Args:
        topic: The meeting subject/topic
        time: When the meeting should occur (e.g., "Monday at 2 PM")
        participant_email: Email of the person to meet with
        
    Returns:
        Confirmation message
    """
    # Mock implementation - in real scenario, integrate with Google Calendar API
    return f"✅ Meeting scheduled: '{topic}' with {participant_email} on {time}"

@tool
def send_email(to: str, subject: str, body: str) -> str:
    """
    Sends an email to the specified recipient.
    
    Args:
        to: Recipient email address
        subject: Email subject line
        body: Email body content
        
    Returns:
        Success or error message
    """
    try:
        # Mock implementation - replace with real SMTP if needed
        return f"📧 Email sent to {to}\nSubject: {subject}\nBody: {body}"
        
    except Exception as e:
        return f"❌ Failed to send email: {str(e)}"

# List of all tools to be used by the agent
tools = [schedule_meeting, send_email]