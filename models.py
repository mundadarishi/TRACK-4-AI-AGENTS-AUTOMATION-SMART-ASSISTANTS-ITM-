"""
models.py — Pydantic models for request/response validation.
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# ── Task Models ──────────────────────────────────────────────

class TaskCreate(BaseModel):
    """Natural language or structured task input."""
    raw_input: Optional[str] = None   # Natural language: "AI assignment, deadline 25 April..."
    subject: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = ""
    deadline: Optional[str] = None
    teacher: Optional[str] = ""
    teacher_id: Optional[int] = None
    platform: Optional[str] = "manual"

class TaskUpdate(BaseModel):
    """Partial task update."""
    subject: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    deadline: Optional[str] = None
    teacher: Optional[str] = None
    teacher_id: Optional[int] = None
    platform: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[int] = None

class TaskResponse(BaseModel):
    """Full task with computed simulation fields."""
    id: int
    subject: str
    title: str
    description: str
    deadline: str
    teacher: str
    teacher_id: Optional[int] = None
    platform: str
    status: str
    priority: int
    gravity_strength: float
    estimated_hours: float
    complexity: str
    color: str
    position_x: float
    position_y: float
    velocity_x: float
    velocity_y: float
    created_at: str
    hours_remaining: Optional[float] = None
    urgency_label: Optional[str] = None

# ── Chat Models ──────────────────────────────────────────────

class ChatMessage(BaseModel):
    """User chat message."""
    message: str

class ChatResponse(BaseModel):
    """AI chat response."""
    reply: str
    action_type: Optional[str] = None  # "info", "task_list", "study_plan", "email", "create_task"
    data: Optional[dict] = None

# ── AI Models ────────────────────────────────────────────────

class StudyPlanRequest(BaseModel):
    """Request study plan for a task or all tasks."""
    task_id: Optional[int] = None   # None = plan for all tasks

class StudyPlanResponse(BaseModel):
    """AI-generated study plan."""
    plan: str
    tasks: List[dict]
    total_hours: float

class EmailRequest(BaseModel):
    """Email generation request."""
    task_id: int
    purpose: str = "deadline_extension"  # or "submission", "query"

class EmailResponse(BaseModel):
    """Generated email."""
    to: str
    subject: str
    body: str
    simulated_sent: bool = False

class ExtractionResult(BaseModel):
    """AI-extracted task data from natural language."""
    subject: str
    title: str
    description: str
    deadline: str
    teacher: str
    complexity: str
    estimated_hours: float
    confidence: float

# ── Teacher Models ───────────────────────────────────────────

class TeacherBase(BaseModel):
    name: str
    email: Optional[str] = ""
    department: Optional[str] = ""
    subject: Optional[str] = ""
    office_hours: Optional[str] = ""
    phone: Optional[str] = ""
    avatar_color: Optional[str] = "#6366f1"

class TeacherCreate(TeacherBase):
    pass

class TeacherUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    department: Optional[str] = None
    subject: Optional[str] = None
    office_hours: Optional[str] = None
    phone: Optional[str] = None
    avatar_color: Optional[str] = None

class TeacherResponse(TeacherBase):
    id: int
    created_at: str
