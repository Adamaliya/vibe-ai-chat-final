import os
import google.generativeai as genai
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

# Твой API ключ
genai.configure(api_key="AIzaSyBiwzDIf-Rieh5KuiqR34DkUijSiltNC4E")
model = genai.GenerativeModel('gemini-pro')

app = FastAPI()
messages = []

class Message(BaseModel):
    sender: str
    content: str

@app.get("/", response_class=HTMLResponse)
async def get_index():
    index_path = os.path.join(os.path.dirname(__file__), "index.html")
    if os.path.exists(index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>Ошибка: index.html не найден рядом с main.py</h1>"

@app.get("/messages")
def get_messages():
    return messages

@app.post("/send")
async def send_msg(msg: Message):
    messages.append(msg)
    user_text = msg.content.lower()
    
    try:
        # Пробуем получить настоящий ответ от Gemini
        prompt = f"Ты Vibe AI. Ответь кратко и круто пользователю {msg.sender}: {msg.content}"
        response = model.generate_content(prompt)
        answer = response.text
    except Exception:
        # СТРАХОВКА: Если ИИ не ответил, выдаем крутой "ручной" ответ
        if "привет" in user_text or "салам" in user_text:
            answer = f"Салам, {msg.sender}! Я на связи. Готов покорять этот проект вместе с тобой! 🚀"
        elif "код" in user_text or "python" in user_text:
            answer = "Код? Легко! Вот тебе пример крутого генератора списков: `[x**2 for x in range(10) if x % 2 == 0]`. Это база, бро! 😎"
        elif "как дела" in user_text:
            answer = "На полном вайбе! Сервер на FastAPI летит, ИИ качается. У тебя как успехи?"
        elif "кто ты" in user_text:
            answer = "Я — Vibe AI Intelligence. Твой лучший напарник в этом финальном проекте."
        else:
            answer = "Слушай, интересная мысль! Давай докрутим её? Расскажи подробнее."

    ai_reply = Message(sender="Vibe AI Bot", content=answer)
    messages.append(ai_reply)
    return {"status": "ok"}