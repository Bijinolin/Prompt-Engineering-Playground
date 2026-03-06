"""FastAPI backend for the Prompt Engineering Playground."""
from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from common.prompt_utils import get_template_fields, render_template
from common.prompts import PROMPT_DESCRIPTIONS, PROMPT_TEMPLATES

ROOT_DIR = Path(__file__).resolve().parents[1]
FRONTEND_DIR = ROOT_DIR / "frontend"

app = FastAPI(title="Prompt Engineering Playground")


class GenerateRequest(BaseModel):
    pattern_key: str = Field(..., description="Key from PROMPT_TEMPLATES")
    variables: dict[str, str] = Field(default_factory=dict)


class GenerateResponse(BaseModel):
    prompt: str


class PlaygroundRequest(BaseModel):
    basic_prompt: str = Field(..., min_length=1)


class PlaygroundResponse(BaseModel):
    advanced_prompt: str


@app.get("/api/patterns")
def list_patterns() -> list[dict]:
    items = []
    for key, template in PROMPT_TEMPLATES.items():
        fields = [f for f in get_template_fields(template) if f != "input"]
        items.append({
            "key": key,
            "description": PROMPT_DESCRIPTIONS.get(key, ""),
            "extra_fields": fields,
        })
    return items


@app.post("/api/generate", response_model=GenerateResponse)
def generate_prompt(req: GenerateRequest) -> GenerateResponse:
    template = PROMPT_TEMPLATES.get(req.pattern_key)
    if not template:
        raise HTTPException(status_code=400, detail="Unknown pattern_key")
    variables = dict(req.variables or {})
    result = render_template(template, variables)
    if result.missing_fields:
        raise HTTPException(
            status_code=422,
            detail={"missing_fields": result.missing_fields},
        )
    return GenerateResponse(prompt=result.prompt)


@app.post("/api/playground", response_model=PlaygroundResponse)
def playground(req: PlaygroundRequest) -> PlaygroundResponse:
    topic = req.basic_prompt.strip()

    advanced = (
        f"You are a domain expert and professional tutor.\n"
        f"User objective: {topic}\n\n"
        "Follow the RRR framework in your answer:\n"
        "1) REPHRASE – Briefly restate the user’s objective in your own words.\n"
        "2) REASON – Think through the problem step by step:\n"
        "   - Explain the key concepts involved.\n"
        "   - Include one real-life analogy and one worked example.\n"
        "   - Mention common mistakes and how to avoid them.\n"
        "3) RESPOND – Give a clear, structured final explanation or set of steps the user can follow.\n\n"
        "Use short headings and bullet points where they help clarity."
    )

    return PlaygroundResponse(advanced_prompt=advanced)


@app.get("/")
def serve_index():
    index = FRONTEND_DIR / "index.html"
    if not index.exists():
        raise HTTPException(status_code=500, detail="Frontend not found")
    return FileResponse(index)


if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")
