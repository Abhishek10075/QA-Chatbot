import os
import chainlit as cl
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=gemini_api_key)

# Load model
model = genai.GenerativeModel("gemini-2.0-flash")

# On chat start
@cl.on_chat_start
async def handle_chat_start():
    await cl.Message(content="Hello! How can I help you today?").send()


# On user message
@cl.on_message
async def handle_message(message: cl.Message):
    prompt = message.content

    # Generate response
    response = model.generate_content(prompt)

    # Get text output
    response_text = response.text if hasattr(response, 'text') else "No response!"

    await cl.Message(content=response_text).send()


    #Run the code:chainlit run main.py --watch
    