from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import uuid
import os
import shutil

from agents.conversation_orchestrator import ConversationOrchestrator
from services.speech_service import speech_to_text, text_to_speech

app = FastAPI()
orchestrator = ConversationOrchestrator()

BASE_AUDIO_DIR = "temp_audio"
INPUT_AUDIO_DIR = os.path.join(BASE_AUDIO_DIR, "input")
OUTPUT_AUDIO_DIR = os.path.join(BASE_AUDIO_DIR, "output")

os.makedirs(INPUT_AUDIO_DIR, exist_ok=True)
os.makedirs(OUTPUT_AUDIO_DIR, exist_ok=True)


class ChatRequest(BaseModel):
    session_id: str
    message: str


@app.post("/chat")
def chat(input: ChatRequest):
    response = orchestrator.handle(
        user_input=input.message,
        session_id=input.session_id
    )
    return {"response": response}


@app.post("/voice-chat")
def voice_chat(session_id: str, audio: UploadFile = File(...)):
    # Create session folders
    session_input_dir = os.path.join(INPUT_AUDIO_DIR, session_id)
    session_output_dir = os.path.join(OUTPUT_AUDIO_DIR, session_id)

    os.makedirs(session_input_dir, exist_ok=True)
    os.makedirs(session_output_dir, exist_ok=True)

    # Save input audio
    input_audio_filename = f"{uuid.uuid4()}.wav"
    input_audio_path = os.path.join(session_input_dir, input_audio_filename)

    with open(input_audio_path, "wb") as f:
        shutil.copyfileobj(audio.file, f)

    # Speech to Text
    recognized_text = speech_to_text(input_audio_path)

    # Agent processing
    response_text = orchestrator.handle(
        user_input=recognized_text,
        session_id=session_id
    )

    # Text to Speech
    output_audio_filename = f"{uuid.uuid4()}_response.wav"
    output_audio_path = os.path.join(session_output_dir, output_audio_filename)

    text_to_speech(response_text, output_audio_path)

    return {
        "recognized_text": recognized_text,
        "response_text": response_text,
        "input_audio_path": input_audio_path,
        "output_audio_path": output_audio_path
    }
