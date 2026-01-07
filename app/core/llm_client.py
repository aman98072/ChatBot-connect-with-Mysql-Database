from app.config.constant import MODEL_NAME, TEMPERATURE, MAX_TOKENS
from dotenv import load_dotenv
from groq import Groq

load_dotenv() # load .env file
client = Groq() # load groq client

def llmResponse(messages, model = MODEL_NAME, temperature = TEMPERATURE, max_tokens = MAX_TOKENS): 
    result = client.chat.completions.create(
        model = model,
        temperature = temperature,
        max_tokens = max_tokens,
        messages = messages
    )

    return result.choices[0].message.content

 