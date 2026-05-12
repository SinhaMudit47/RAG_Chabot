from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from app.services.memory_service import (
    get_history,
    add_message
)

from app.services.rag_service import retrieve_context
from app.services.agent_service import use_tools
from app.services.llm_service import generate_response

router = APIRouter()

class ChatRequest(BaseModel):
    session_id: str
    message: str

@router.post("/chat")

async def chat(request: ChatRequest):

    history = get_history(request.session_id)

    context = retrieve_context(request.message)

    tool_result = use_tools(request.message)

    stream = generate_response(
        query=request.message,
        history=history,
        context=context,
        tool_result=tool_result or ""
    )

    def event_stream():

        full_response = ""

        for chunk in stream:

            delta = chunk.choices[0].delta.content

            if delta:
                full_response += delta
                yield delta

        add_message(
            request.session_id,
            "user",
            request.message
        )

        add_message(
            request.session_id,
            "assistant",
            full_response
        )

    return StreamingResponse(
        event_stream(),
        media_type="text/plain"
    )