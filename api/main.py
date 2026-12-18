
"""FastAPI application for Smart Customer Support."""

import logging
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from api.schemas import ChatRequest, ChatResponse
from services.support_service import get_support_service

logger = logging.getLogger(__name__)

# ==========================================
# 1. Create FastAPI Application
# ==========================================

app = FastAPI(
    title="Smart Customer Support API",
    description="Multi-agent AI customer support system for an electronics store.",
    version="1.0.0",
)


# ==========================================
# 2. Configure CORS
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "https://smart-customer-support-frontend.onrender.com",

    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# 3. Health Check Endpoint
# ==========================================

@app.get("/health")
def health_check():
    """Check whether the API is running."""

    return {
        "status": "healthy",
        "service": "Smart Customer Support API",
    }


# ==========================================
# 4. Customer Chat Endpoint
# ==========================================

@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Process a customer message using the support supervisor."""

    try:
        # Create a new ID if this is a new conversation.
        conversation_id = request.conversation_id or str(uuid4())

        # Get the shared support service.
        support_service = get_support_service()

        # Process the customer message.
        answer = support_service.process_message(
            message=request.message,
            conversation_id=conversation_id,
        )

        return ChatResponse(
            answer=answer,
            conversation_id=conversation_id,
            success=True,
        )
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error

    except Exception as error:
        logger.exception("Error while processing customer message")

        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your request.",
        ) from error
    