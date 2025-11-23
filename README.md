# WhatsApp AI Executive Assistant

A WhatsApp chatbot powered by Groq (llama-3.1-8b-instant) + LangChain.  
The bot acts as a personal AI executive assistant that can schedule meetings, send emails, and remember past conversations using persistent SQLite memory.

-------------------------------------------------------------

## Project Structure
WhatsApp_AI_Executive_Assistan/
├── .venv/                    Virtual environment  
├── main.py                   Flask server (webhook handler)  
├── agent.py                  LangChain agent logic (Groq LLM)  
├── tools.py                  Custom tools (email, scheduling)  
├── requirements.txt          Python dependencies  
├── .env                      API keys (DO NOT COMMIT)  
├── chat_history.db           SQLite memory database  
└── README.md                 Documentation  

-------------------------------------------------------------

## 1. Install Dependencies

Create and activate virtual environment:

Windows:
    python -m venv .venv
    .venv\Scripts\activate

Mac/Linux:
    python -m venv .venv
    source .venv/bin/activate

Install packages:
    pip install -r requirements.txt

-------------------------------------------------------------

## 2. Configure API Keys

Create a `.env` file in the project root and add:

TWILIO_ACCOUNT_SID=your_twilio_sid_here  
TWILIO_AUTH_TOKEN=your_twilio_token_here  

# Groq Model Setup  
GROQ_API_KEY=your_groq_api_key_here  
MODEL_NAME=llama-3.1-8b-instant  

How to get Groq API Key:
1. Go to https://console.groq.com  
2. Click “API Keys”  
3. Create a new key  
4. Copy and paste it into `.env`

-------------------------------------------------------------

## 3. Run the Server

Start the Python server:
    python main.py

Server will run on:
    http://localhost:5000
Webhook URL:
    /bot

-------------------------------------------------------------

## 4. Expose Server Using ngrok

Start ngrok:
    ngrok http 5000

Copy the HTTPS URL and set it as Twilio WhatsApp Webhook:
    https://your-ngrok-url.ngrok.io/bot

-------------------------------------------------------------

## 5. Setup Twilio WhatsApp Sandbox

1. Go to https://www.twilio.com  
2. Open Messaging → Try it out → WhatsApp  
3. Join the sandbox using the given code  
4. Set webhook to:
   https://your-ngrok-url.ngrok.io/bot

-------------------------------------------------------------

## 6. How Memory Works (Important)

The bot identifies each user by their WhatsApp number:
    session_id = whatsapp:+92300xxxxxxx

Memory is stored in:
    chat_history.db

Even after restarting the server, the bot remembers past conversations.

-------------------------------------------------------------

## 7. Testing

Test Memory:
1. Send: “My secret code is Blue-Owl”
2. Stop server
3. Start server again
4. Send: “What is my secret code?”
Expected: “Blue-Owl”

Test Tools:
1. “Schedule a meeting with Ali on Monday at 2 PM”
2. “Send an email to hr@company.com saying I will be late.”

-------------------------------------------------------------

## 8. Requirements

- Python 3.11+
- Groq API key
- Twilio WhatsApp Sandbox
- ngrok

-------------------------------------------------------------

## 9. Features

- WhatsApp Integration  
- Persistent Memory (SQLite)  
- Meeting Scheduler Tool  
- Email Sending Tool  
- Groq Llama 3.1 Model  
- LangChain Agent with Tools  

-------------------------------------------------------------

## 10. .gitignore (Recommended)

.env  
.venv/  
__pycache__/  
*.pyc  
chat_history.db  
*.db  
.DS_Store  

-------------------------------------------------------------

## 11. Troubleshooting

Issue: python-dotenv error  
- Ensure `.env` only contains valid lines

Issue: Server not receiving messages  
- ngrok must be running  
- Twilio webhook must match exact URL  
- WhatsApp sandbox must be joined  

Issue: Wrong model or API  
- Ensure `MODEL_NAME=llama-3.1-8b-instant`  
- Groq key must be valid  

-------------------------------------------------------------

## Author
Umer Iqbal  
WhatsApp AI Executive Assistant – Internship Project

-------------------------------------------------------------

## License
MIT License
