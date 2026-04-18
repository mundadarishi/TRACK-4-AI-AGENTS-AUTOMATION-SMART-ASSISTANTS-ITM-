"""
main.py — Antigravity Academic AI System — FastAPI Application

A physics-inspired AI system for autonomous academic task management.
Tasks float in space: deadlines create gravitational pull.

AI Core Loop: Observe → Analyze → Simulate → Decide → Act
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import init_db, seed_demo_data
from routers import tasks, chat, ai, teachers


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown lifecycle."""
    print("[*] Antigravity Academic AI System starting...")
    await init_db()
    await seed_demo_data()
    print("[OK] System ready - tasks entering orbit!")
    yield
    print("[*] System shutting down - returning to gravity...")


app = FastAPI(
    title="Antigravity Academic AI System",
    description="Autonomous AI-driven academic task management with physics simulation",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount routers
app.include_router(tasks.router)
app.include_router(chat.router)
app.include_router(ai.router)
app.include_router(teachers.router)


@app.get("/")
async def root():
    """Health check / welcome."""
    return {
        "system": "Antigravity Academic AI",
        "status": "online",
        "version": "1.0.0",
        "message": "🛸 Welcome to the Antigravity Academic AI System. Tasks are floating in space!",
        "endpoints": {
            "tasks": "/api/tasks",
            "chat": "/api/chat",
            "simulation": "/api/tasks/simulation",
            "study_plan": "/api/ai/study-plan",
            "email": "/api/ai/email",
            "priorities": "/api/ai/priorities",
            "docs": "/docs",
        },
    }


@app.get("/api/status")
async def system_status():
    """Get system status with task summary."""
    from database import get_db
    from services.gravity_engine import compute_hours_remaining, compute_urgency_label
    
    db = await get_db()
    try:
        cursor = await db.execute("SELECT COUNT(*) FROM tasks WHERE status = 'active'")
        active = (await cursor.fetchone())[0]
        
        cursor = await db.execute("SELECT COUNT(*) FROM tasks WHERE status = 'completed'")
        completed = (await cursor.fetchone())[0]
        
        cursor = await db.execute(
            "SELECT deadline FROM tasks WHERE status = 'active' ORDER BY deadline ASC LIMIT 1"
        )
        row = await cursor.fetchone()
        next_deadline = None
        urgency = "NONE"
        if row:
            hours = compute_hours_remaining(row[0])
            urgency = compute_urgency_label(hours)
            next_deadline = row[0]
        
        return {
            "active_tasks": active,
            "completed_tasks": completed,
            "next_deadline": next_deadline,
            "overall_urgency": urgency,
            "ai_mode": "openai" if __import__("services.ai_service", fromlist=["USE_AI"]).USE_AI else "fallback",
        }
    finally:
        await db.close()
