"""
database.py — SQLite setup, schema creation, and demo data seeding.
"""
import aiosqlite
import os
from datetime import datetime, timedelta

DB_PATH = os.path.join(os.path.dirname(__file__), "antigravity.db")

async def get_db():
    """Get an async database connection."""
    db = await aiosqlite.connect(DB_PATH)
    db.row_factory = aiosqlite.Row
    return db

async def init_db():
    """Create tables if they don't exist."""
    db = await get_db()
    try:
        # Teachers table
        await db.execute("""
            CREATE TABLE IF NOT EXISTS teachers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT DEFAULT '',
                department TEXT DEFAULT '',
                subject TEXT DEFAULT '',
                office_hours TEXT DEFAULT '',
                phone TEXT DEFAULT '',
                avatar_color TEXT DEFAULT '#6366f1',
                created_at TEXT DEFAULT (datetime('now'))
            )
        """)

        # Tasks table (with platform field)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject TEXT NOT NULL,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                deadline TEXT NOT NULL,
                teacher TEXT DEFAULT '',
                teacher_id INTEGER DEFAULT NULL,
                platform TEXT DEFAULT 'manual',
                status TEXT DEFAULT 'active',
                priority INTEGER DEFAULT 5,
                gravity_strength REAL DEFAULT 0.0,
                estimated_hours REAL DEFAULT 2.0,
                complexity TEXT DEFAULT 'simple',
                color TEXT DEFAULT '#00ff88',
                position_x REAL DEFAULT 0.0,
                position_y REAL DEFAULT 0.0,
                velocity_x REAL DEFAULT 0.0,
                velocity_y REAL DEFAULT 0.0,
                created_at TEXT DEFAULT (datetime('now')),
                FOREIGN KEY (teacher_id) REFERENCES teachers(id)
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                action_type TEXT DEFAULT NULL,
                created_at TEXT DEFAULT (datetime('now'))
            )
        """)
        await db.commit()
    finally:
        await db.close()

async def seed_demo_data():
    """Seed the database with demo teachers and assignments if empty."""
    db = await get_db()
    try:
        cursor = await db.execute("SELECT COUNT(*) as count FROM tasks")
        row = await cursor.fetchone()
        if row[0] > 0:
            return  # Already seeded

        # ── Seed Teachers ────────────────────────────────────
        teachers = [
            {
                "name": "Dr. Sharma",
                "email": "sharma@itm.edu",
                "department": "Computer Science",
                "subject": "Artificial Intelligence",
                "office_hours": "Mon & Wed 2:00-4:00 PM",
                "phone": "+91 98765 43210",
                "avatar_color": "#6366f1",
            },
            {
                "name": "Prof. Gupta",
                "email": "gupta@itm.edu",
                "department": "Mathematics",
                "subject": "Mathematics",
                "office_hours": "Tue & Thu 10:00 AM-12:00 PM",
                "phone": "+91 98765 43211",
                "avatar_color": "#3b82f6",
            },
            {
                "name": "Dr. Patel",
                "email": "patel@itm.edu",
                "department": "Humanities",
                "subject": "History",
                "office_hours": "Mon & Fri 11:00 AM-1:00 PM",
                "phone": "+91 98765 43212",
                "avatar_color": "#f59e0b",
            },
            {
                "name": "Prof. Singh",
                "email": "singh@itm.edu",
                "department": "Physics",
                "subject": "Physics",
                "office_hours": "Wed & Fri 3:00-5:00 PM",
                "phone": "+91 98765 43213",
                "avatar_color": "#ef4444",
            },
            {
                "name": "Dr. Mehta",
                "email": "mehta@itm.edu",
                "department": "Languages",
                "subject": "English",
                "office_hours": "Tue & Thu 1:00-3:00 PM",
                "phone": "+91 98765 43214",
                "avatar_color": "#22c55e",
            },
            {
                "name": "Prof. Desai",
                "email": "desai@itm.edu",
                "department": "Computer Science",
                "subject": "Database Systems",
                "office_hours": "Mon & Wed 10:00 AM-12:00 PM",
                "phone": "+91 98765 43215",
                "avatar_color": "#8b5cf6",
            },
            {
                "name": "Dr. Joshi",
                "email": "joshi@itm.edu",
                "department": "Computer Science",
                "subject": "Web Development",
                "office_hours": "Tue & Fri 2:00-4:00 PM",
                "phone": "+91 98765 43216",
                "avatar_color": "#ec4899",
            },
            {
                "name": "Prof. Kulkarni",
                "email": "kulkarni@itm.edu",
                "department": "Chemistry",
                "subject": "Chemistry",
                "office_hours": "Wed & Thu 11:00 AM-1:00 PM",
                "phone": "+91 98765 43217",
                "avatar_color": "#14b8a6",
            },
        ]

        teacher_ids = {}
        for t in teachers:
            cursor = await db.execute(
                """INSERT INTO teachers (name, email, department, subject, office_hours, phone, avatar_color)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (t["name"], t["email"], t["department"], t["subject"],
                 t["office_hours"], t["phone"], t["avatar_color"]),
            )
            teacher_ids[t["name"]] = cursor.lastrowid

        # ── Seed Assignments ─────────────────────────────────
        now = datetime.now()
        demo_tasks = [
            {
                "subject": "Artificial Intelligence",
                "title": "Build AI Chatbot",
                "description": "Create a chatbot using NLP techniques with intent recognition and response generation",
                "deadline": (now + timedelta(days=7)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Dr. Sharma",
                "teacher_id": teacher_ids["Dr. Sharma"],
                "platform": "teams",
                "complexity": "complex",
                "estimated_hours": 10.0,
                "priority": 8,
            },
            {
                "subject": "Mathematics",
                "title": "Linear Algebra Worksheet",
                "description": "Complete worksheet on matrix operations and eigenvalues",
                "deadline": (now + timedelta(days=2)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Prof. Gupta",
                "teacher_id": teacher_ids["Prof. Gupta"],
                "platform": "classroom",
                "complexity": "simple",
                "estimated_hours": 2.0,
                "priority": 9,
            },
            {
                "subject": "History",
                "title": "Essay on Industrial Revolution",
                "description": "Write a 2000-word essay on the impact of the Industrial Revolution on modern society",
                "deadline": (now + timedelta(days=4)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Dr. Patel",
                "teacher_id": teacher_ids["Dr. Patel"],
                "platform": "moodle",
                "complexity": "medium",
                "estimated_hours": 5.0,
                "priority": 7,
            },
            {
                "subject": "Physics",
                "title": "Lab Report: Pendulum Experiment",
                "description": "Document findings from the simple pendulum experiment with error analysis",
                "deadline": (now + timedelta(days=1)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Prof. Singh",
                "teacher_id": teacher_ids["Prof. Singh"],
                "platform": "teams",
                "complexity": "medium",
                "estimated_hours": 4.0,
                "priority": 10,
            },
            {
                "subject": "English",
                "title": "Presentation on Shakespeare",
                "description": "Prepare a 15-minute presentation on Shakespeare's influence on modern literature",
                "deadline": (now + timedelta(days=12)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Dr. Mehta",
                "teacher_id": teacher_ids["Dr. Mehta"],
                "platform": "classroom",
                "complexity": "medium",
                "estimated_hours": 6.0,
                "priority": 4,
            },
            {
                "subject": "Database Systems",
                "title": "ER Diagram for Library System",
                "description": "Design a complete ER diagram with normalization up to 3NF for a library management system",
                "deadline": (now + timedelta(days=3)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Prof. Desai",
                "teacher_id": teacher_ids["Prof. Desai"],
                "platform": "teams",
                "complexity": "medium",
                "estimated_hours": 4.0,
                "priority": 8,
            },
            {
                "subject": "Web Development",
                "title": "Portfolio Website",
                "description": "Build a responsive personal portfolio website using HTML, CSS, and JavaScript",
                "deadline": (now + timedelta(days=6)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Dr. Joshi",
                "teacher_id": teacher_ids["Dr. Joshi"],
                "platform": "classroom",
                "complexity": "complex",
                "estimated_hours": 12.0,
                "priority": 7,
            },
            {
                "subject": "Chemistry",
                "title": "Organic Chemistry Lab Report",
                "description": "Write up the titration experiment results with chemical equations and observations",
                "deadline": (now + timedelta(days=2, hours=12)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Prof. Kulkarni",
                "teacher_id": teacher_ids["Prof. Kulkarni"],
                "platform": "moodle",
                "complexity": "medium",
                "estimated_hours": 3.0,
                "priority": 9,
            },
            {
                "subject": "Artificial Intelligence",
                "title": "Research Paper Summary",
                "description": "Summarize and present key findings from 3 recent AI research papers on transformers",
                "deadline": (now + timedelta(days=5)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Dr. Sharma",
                "teacher_id": teacher_ids["Dr. Sharma"],
                "platform": "teams",
                "complexity": "medium",
                "estimated_hours": 6.0,
                "priority": 6,
            },
            {
                "subject": "Mathematics",
                "title": "Probability & Statistics Quiz Prep",
                "description": "Solve practice problems on Bayes theorem, distributions, and hypothesis testing",
                "deadline": (now + timedelta(days=1, hours=6)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Prof. Gupta",
                "teacher_id": teacher_ids["Prof. Gupta"],
                "platform": "manual",
                "complexity": "simple",
                "estimated_hours": 2.0,
                "priority": 10,
            },
            {
                "subject": "Physics",
                "title": "Optics Assignment",
                "description": "Solve numerical problems on refraction, lens formula, and wave optics",
                "deadline": (now + timedelta(days=8)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Prof. Singh",
                "teacher_id": teacher_ids["Prof. Singh"],
                "platform": "classroom",
                "complexity": "simple",
                "estimated_hours": 3.0,
                "priority": 5,
            },
            {
                "subject": "Web Development",
                "title": "React Todo App",
                "description": "Build a full CRUD todo application using React with state management and local storage",
                "deadline": (now + timedelta(days=10)).strftime("%Y-%m-%d %H:%M"),
                "teacher": "Dr. Joshi",
                "teacher_id": teacher_ids["Dr. Joshi"],
                "platform": "teams",
                "complexity": "complex",
                "estimated_hours": 8.0,
                "priority": 5,
            },
        ]

        import random
        for task in demo_tasks:
            await db.execute(
                """INSERT INTO tasks (subject, title, description, deadline, teacher, teacher_id,
                   platform, complexity, estimated_hours, priority, status,
                   position_x, position_y, velocity_x, velocity_y)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'active', ?, ?, ?, ?)""",
                (
                    task["subject"], task["title"], task["description"],
                    task["deadline"], task["teacher"], task["teacher_id"],
                    task["platform"], task["complexity"],
                    task["estimated_hours"], task["priority"],
                    random.uniform(100, 700), random.uniform(100, 500),
                    random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5),
                ),
            )
        await db.commit()
        print(f"[OK] Demo data seeded: {len(teachers)} teachers, {len(demo_tasks)} assignments!")
    finally:
        await db.close()
