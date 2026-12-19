from contextlib import asynccontextmanager
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.requests import Request

from app.assistant import generate_reply
from app.database import init_db, list_conversations, save_conversation

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="LeadFlow AI",
    description="A free customer-support automation demo.",
    version="0.1.0",
    lifespan=lifespan,
)
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    conversations = list_conversations()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "conversations": conversations,
            "total": len(conversations),
            "needs_human": sum(c["status"] == "needs_human" for c in conversations),
        },
    )

@app.post("/chat")
async def chat(
    customer_name: str = Form(...),
    customer_email: str = Form(""),
    message: str = Form(...),
):
    name = customer_name.strip()[:80]
    email = customer_email.strip()[:160]
    message = message.strip()[:2000]
    if not name or not message:
        return RedirectResponse(url="/", status_code=303)

    response, status = generate_reply(message)
    save_conversation(name, email, message, response, status)
    return RedirectResponse(url="/", status_code=303)

@app.get("/health")
async def health():
    return {"status": "ok", "service": "LeadFlow AI"}

@app.get("/api/conversations")
async def api_conversations():
    return {"items": list_conversations()}
