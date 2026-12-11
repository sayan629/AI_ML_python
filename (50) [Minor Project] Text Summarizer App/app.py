
from pathlib import Path
import re

import torch
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
from transformers import T5ForConditionalGeneration, T5Tokenizer


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_DIR = BASE_DIR / "saved_summary_model"
TEMPLATE_DIR = BASE_DIR / "templates"


# ==========================================
# 2. INITIALIZE FASTAPI
# ==========================================

app = FastAPI(
    title="Text Summarizer App",
    description="Text Summarization using T5",
    version="1.0"
)

templates = Jinja2Templates(directory=str(TEMPLATE_DIR))


# ==========================================
# 3. DEVICE CONFIGURATION
# ==========================================

if torch.cuda.is_available():
    device = torch.device("cuda")
elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
    device = torch.device("mps")
else:
    device = torch.device("cpu")

print(f"Using device: {device}")


# ==========================================
# 4. LOAD TRAINED MODEL AND TOKENIZER
# ==========================================

if not MODEL_DIR.exists():
    raise FileNotFoundError(
        f"Model directory not found: {MODEL_DIR}"
    )

tokenizer = T5Tokenizer.from_pretrained(str(MODEL_DIR))

model = T5ForConditionalGeneration.from_pretrained(
    str(MODEL_DIR)
)

model.to(device)
model.eval()

print("T5 model and tokenizer loaded successfully!")


# ==========================================
# 5. INPUT VALIDATION
# ==========================================

class DialogueInput(BaseModel):
    dialogue: str = Field(
        ...,
        min_length=1,
        description="Enter the dialogue you want to summarize."
    )


# ==========================================
# 6. DATA CLEANING
# ==========================================

def clean_data(text: str) -> str:

    text = re.sub(r"\r\n", " ", text)
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"<.*?>", " ", text)

    text = text.strip().lower()

    return text


# ==========================================
# 7. TEXT SUMMARIZATION
# ==========================================

def summarize_dialogue(dialogue: str) -> str:

    dialogue = clean_data(dialogue)

    if not dialogue:
        raise ValueError("Dialogue cannot be empty.")

    # Tokenization
    inputs = tokenizer(
        dialogue,
        padding="max_length",
        max_length=512,
        truncation=True,
        return_tensors="pt"
    )

    # Move tensors to selected device
    inputs = {
        key: value.to(device)
        for key, value in inputs.items()
    }

    # Generate summary
    with torch.inference_mode():

        targets = model.generate(
            input_ids=inputs["input_ids"],
            attention_mask=inputs["attention_mask"],
            max_length=150,
            num_beams=4,
            early_stopping=True
        )

    # Decode generated token IDs
    summary = tokenizer.decode(
        targets[0],
        skip_special_tokens=True
    )

    return summary


# ==========================================
# 8. API ENDPOINTS
# ==========================================

# Home page
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


# Summarization API
@app.post("/summarize/")
async def summarize(dialogue_input: DialogueInput):

    try:

        summary = summarize_dialogue(
            dialogue_input.dialogue
        )

        return {
            "summary": summary
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# Health check
@app.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "model": "T5",
        "device": str(device)
    }
