from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.services.llm import get_ai_response

app = FastAPI()

# Enable CORS for your Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:3000'],
    allow_methods=['*'],
    allow_headers=['*'],
)


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str


conversation_history: list[ChatMessage] = []


@app.post('/api/chat')
async def chat(chat_request: ChatRequest):
    conversation_history.append(ChatMessage(role='user', content=chat_request.message))

    response_text = await get_ai_response([m.model_dump() for m in conversation_history])
    conversation_history.append(ChatMessage(role='model', content=response_text))

    print(f'conversation_history: {conversation_history}')

    return {'content': response_text}
