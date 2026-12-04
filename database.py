import sqlite3
from pathlib import Path
from auth import hash_password, verify_password

DB_PATH = Path(__file__).resolve().parent / "nyaya_mitra.db"

def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    with connect() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('admin','lawyer','citizen')),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS lawyer_profiles (
            user_id INTEGER PRIMARY KEY,
            phone TEXT DEFAULT '',
            state TEXT DEFAULT '',
            district TEXT DEFAULT '',
            tehsil TEXT DEFAULT '',
            specialization TEXT DEFAULT '',
            experience INTEGER DEFAULT 0,
            bar_id TEXT DEFAULT '',
            status TEXT NOT NULL DEFAULT 'pending',
            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
        );
        """)
    ensure_admin()

def ensure_admin():
    import os
    email = os.getenv("NYAYA_ADMIN_EMAIL", "").strip().lower()
    password = os.getenv("NYAYA_ADMIN_PASSWORD", "")
    name = os.getenv("NYAYA_ADMIN_NAME", "Nyaya Mitra Admin")
    if not email or not password:
        return
    with connect() as conn:
        existing = conn.execute("SELECT id FROM users WHERE email=?", (email,)).fetchone()
        if not existing:
            conn.execute("INSERT INTO users(name,email,password_hash,role) VALUES(?,?,?,'admin')",
                         (name, email, hash_password(password)))

def create_user(name, email, password, role):
    if role not in ("citizen", "lawyer"):
        raise ValueError("Invalid account type.")
    with connect() as conn:
        try:
            cur = conn.execute("INSERT INTO users(name,email,password_hash,role) VALUES(?,?,?,?)",
                               (name, email, hash_password(password), role))
        except sqlite3.IntegrityError:
            raise ValueError("An account with this email already exists.")
        if role == "lawyer":
            conn.execute("INSERT INTO lawyer_profiles(user_id) VALUES(?)", (cur.lastrowid,))

def authenticate_user(email, password):
    with connect() as conn:
        row = conn.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
    if row and verify_password(password, row["password_hash"]):
        return {"id": row["id"], "name": row["name"], "email": row["email"], "role": row["role"]}
    return None

def get_user(user_id):
    with connect() as conn:
        row = conn.execute("SELECT id,name,email,role FROM users WHERE id=?", (user_id,)).fetchone()
    return dict(row) if row else None

def get_lawyer_profile(user_id):
    with connect() as conn:
        row = conn.execute("SELECT * FROM lawyer_profiles WHERE user_id=?", (user_id,)).fetchone()
    return dict(row) if row else {"status": "pending", "phone": "", "state": "", "district": "", "tehsil": "", "specialization": "", "experience": 0, "bar_id": ""}

def update_lawyer_profile(user_id, phone, state, district, tehsil, specialization, experience, bar_id):
    with connect() as conn:
        conn.execute("""UPDATE lawyer_profiles SET phone=?,state=?,district=?,tehsil=?,
                     specialization=?,experience=?,bar_id=?,status='pending' WHERE user_id=?""",
                     (phone.strip(), state.strip(), district.strip(), tehsil.strip(),
                      specialization.strip(), int(experience), bar_id.strip(), user_id))

def search_lawyers(state="", district="", tehsil="", specialization=""):
    query = """SELECT u.name,p.phone,p.state,p.district,p.tehsil,p.specialization,
               p.experience,p.bar_id FROM lawyer_profiles p JOIN users u ON u.id=p.user_id
               WHERE p.status='approved'"""
    params = []
    for column, value in (("p.state", state), ("p.district", district), ("p.tehsil", tehsil), ("p.specialization", specialization)):
        if value.strip():
            query += f" AND {column} LIKE ?"
            params.append(f"%{value.strip()}%")
    query += " ORDER BY u.name"
    with connect() as conn:
        return [dict(row) for row in conn.execute(query, params).fetchall()]

def get_dashboard_stats():
    with connect() as conn:
        return {
            "users": conn.execute("SELECT COUNT(*) FROM users").fetchone()[0],
            "lawyers": conn.execute("SELECT COUNT(*) FROM users WHERE role='lawyer'").fetchone()[0],
            "citizens": conn.execute("SELECT COUNT(*) FROM users WHERE role='citizen'").fetchone()[0],
        }

def list_users():
    with connect() as conn:
        rows = conn.execute("SELECT id,name,email,role,created_at FROM users ORDER BY created_at DESC").fetchall()
    return [dict(row) for row in rows]

def get_pending_lawyers():
    with connect() as conn:
        rows = conn.execute("""SELECT u.id AS user_id,u.name,u.email,p.specialization,p.state,p.district
            FROM users u JOIN lawyer_profiles p ON p.user_id=u.id WHERE p.status='pending' ORDER BY u.created_at""").fetchall()
    return [dict(row) for row in rows]

def review_lawyer(user_id, status):
    if status not in ("approved", "rejected"):
        raise ValueError("Invalid review status.")
    with connect() as conn:
        conn.execute("UPDATE lawyer_profiles SET status=? WHERE user_id=?", (status, user_id))
