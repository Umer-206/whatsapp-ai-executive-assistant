from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from agent import get_agent_response
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route('/bot', methods=['POST'])
def bot():
    """
    Webhook endpoint that receives WhatsApp messages from Twilio
    """
    # Extract incoming message details
    incoming_msg = request.values.get('Body', '').strip()
    sender_number = request.values.get('From', '')  # Format: whatsapp:+1234567890
    
    print(f"📱 Received from {sender_number}: {incoming_msg}")
    
    # Get AI response using LangChain agent
    bot_response = get_agent_response(sender_number, incoming_msg)
    
    # Create Twilio response
    resp = MessagingResponse()
    resp.message(bot_response)
    
    return str(resp)

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return {"status": "healthy", "service": "WhatsApp AI Assistant"}, 200

if __name__ == '__main__':
    print("🤖 WhatsApp AI Assistant is running...")
    print("📍 Webhook URL: http://localhost:5000/bot")
    print("🔗 Don't forget to expose this with ngrok!")
    app.run(debug=True, port=5000)