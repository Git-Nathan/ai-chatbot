from google import genai

from app.core.config import settings

MODEL_NAME = 'gemini-3-flash-preview'
client = genai.Client(api_key=settings.google_api_key)


async def get_ai_response(conversation: list[dict[str, str]]) -> str:
    prompt = '\n'.join(f'{m["role"]}: {m["content"]}' for m in conversation)
    response = await client.aio.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )
    return response.text or ''
