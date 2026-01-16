# Auto Voice Agent

A voice-based agent for auto dealership services.
Overview

This project implements a production-grade, multi-agent voice assistant that allows customers to book a car test drive using natural voice interaction.

The system uses Azure OpenAI, Azure Speech Services, and a multi-agent architecture built with Python and FastAPI. Each user interaction is handled within an isolated session, ensuring correctness, safety, and scalability.

Key Capabilities

Voice-based interaction (Speech-to-Text and Text-to-Speech)

Multi-agent collaboration (Conversation, Knowledge, Booking)

LLM-based intent and entity extraction

Session-based memory (no cross-user leakage)

Guarded booking logic (prevents incomplete bookings)

Realistic vehicle knowledge base

Separate storage for input and output audio

Swagger-based testing and debugging

High-Level Architecture
User (Voice)
   ↓
Azure Speech-to-Text
   ↓
Conversation Orchestrator
   ├── Intent Agent (LLM-based)
   ├── Knowledge Agent (Car inventory)
   └── Booking Agent (Scheduling)
   ↓
Azure Text-to-Speech
   ↓
User (Voice)


Each interaction is scoped to a session ID, which mimics a real phone call.

Tech Stack

Language: Python 3.10+

Backend: FastAPI

LLM: Azure OpenAI (GPT-4 / GPT-4o)

Speech: Azure Speech Services (STT + TTS)

Agents: Custom multi-agent orchestration

Storage: In-memory session store (extensible to Redis)

Audio Format: WAV (16kHz, mono recommended)

Project Structure
auto-voice-agent/
│
├── agents/
│   ├── intent_agent.py
│   ├── knowledge_agent.py
│   ├── booking_agent.py
│   └── conversation_orchestrator.py
│
├── services/
│   ├── llm_service.py
│   ├── speech_service.py
│   ├── memory.py
│   └── session_store.py
│
├── data/
│   └── cars.json
│
├── db/
│   └── bookings.py
│
├── api/
│   └── main.py
│
├── temp_audio/
│   ├── input/
│   └── output/
│
├── .env
├── requirements.txt
└── README.md

Knowledge Base

The system uses a structured JSON inventory with real-world vehicle data, including:

SUVs

Toyota RAV4 (Hybrid XLE)

Honda CR-V (EX-L)

Hyundai Tucson (Limited)

Sedans

Toyota Camry (XSE)

Honda Accord (Touring Hybrid)

Hyundai Elantra (Limited)

Each model includes realistic variants and features.

Environment Setup
1. Create Virtual Environment
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

2. Install Dependencies
pip install -r requirements.txt

3. Configure Environment Variables (.env)
AZURE_OPENAI_API_KEY=your_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=your-deployment-name
AZURE_OPENAI_API_VERSION=2024-02-15-preview

AZURE_SPEECH_KEY=your_speech_key
AZURE_SPEECH_REGION=eastus

Running the Application
uvicorn api.main:app --reload


Open Swagger UI:

http://127.0.0.1:8000/docs

API Endpoints
/chat — Text-Based Interaction
{
  "session_id": "session-001",
  "message": "I want to book an SUV test drive"
}


Used for debugging and non-voice testing.

/voice-chat — Voice-Based Interaction

Inputs:

session_id (string)

audio (WAV file)

Outputs:

Recognized text

Assistant response text

Stored audio paths (input & output)

This endpoint simulates a real phone call.

End-to-End Voice Test Flow

Use the same session_id for all steps.

User: “I want to book an SUV for a test drive”

Assistant: Lists available SUVs

User: “Toyota RAV4”

Assistant: Asks for date and time

User: “Tomorrow at eleven AM”

Assistant: Asks for confirmation

User: “Yes, please book it”

Assistant: Confirms booking

The booking is executed only after all required slots are filled.

Audio Storage Design
temp_audio/
├── input/
│   └── session-id/
│       ├── user_input.wav
│
├── output/
│   └── session-id/
│       ├── assistant_response.wav


This separation supports:

Auditing

Debugging

Compliance

Future telephony integration

Safety & Design Principles

Intent ≠ Action (booking is guarded)

Session isolation (no memory bleed)

Slot-filling conversation flow

LLM-based reasoning, not hard rules

Production-ready extensibility

Future Enhancements

Microsoft Graph calendar integration

Azure Communication Services (real phone calls)

Redis-backed session store

Streaming audio via WebSockets

Frontend UI

CRM integration