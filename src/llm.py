import os
import google.generativeai as genai
from src.prompt import system_instruction

genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash-lite",
    system_instruction=system_instruction        
)

chat = model.start_chat(history=[])

def ask_order(user_message, temperature=0):
    response = chat.send_message(
        user_message,
        generation_config=genai.GenerationConfig(temperature=temperature)
    )
    return response.text