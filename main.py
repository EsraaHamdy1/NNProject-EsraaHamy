from fastapi import FastAPI, UploadFile, File
import whisper
from services.diarization import diarize
from services.ai import analyze_text

app = FastAPI()
model = whisper.load_model("base")


@app.post("/process/")
async def process(file: UploadFile = File(...)):
    path = f"temp/{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    # 1. Speech to text
    result = model.transcribe(path)
    text = result["text"]

    # 2. Speaker diarization (REAL)
    speakers = diarize(path)

    # 3. AI analysis (Ollama)
    analysis = analyze_text(text)

    return {"transcript": text, "speakers": speakers, "analysis": analysis}
