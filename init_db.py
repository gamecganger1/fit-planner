# init_db.py
import sqlite3
from werkzeug.security import generate_password_hash

DB = "fitness.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    # users
    c.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        name TEXT,
        age INTEGER,
        gender TEXT,
        height_cm REAL,
        weight_kg REAL,
        activity_level TEXT,
        target_weight_kg REAL,
        weekly_goal REAL,
        profile_pic TEXT,
        diet_type TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # user goals
    c.execute('''
    CREATE TABLE IF NOT EXISTS user_goals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        goal TEXT NOT NULL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    ''')

    # Ensure users table has has_gym column for gym / non-gym distinction
    c.execute("PRAGMA table_info(users)")
    cols = [r[1] for r in c.fetchall()]
    if 'has_gym' not in cols:
        try:
            c.execute("ALTER TABLE users ADD COLUMN has_gym INTEGER DEFAULT 0")
        except Exception:
            # older SQLite versions or permissions might fail; ignore if cannot alter
            pass

    # diet entries
    c.execute('''
    CREATE TABLE IF NOT EXISTS diet_entries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        meal TEXT NOT NULL,        -- Breakfast/Lunch/Dinner/Snack
        item TEXT NOT NULL,
        calories REAL,
        protein REAL,
        fat REAL,
        carbs REAL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    ''')

    # workout entries
    c.execute('''
    CREATE TABLE IF NOT EXISTS workout_entries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        exercise TEXT NOT NULL,
        duration_min REAL,
        calories_burned REAL,
        completed INTEGER DEFAULT 0,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    ''')

    # user tasks / todos (can be used as alarms when due_datetime is set)
    c.execute('''
    CREATE TABLE IF NOT EXISTS user_tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        notes TEXT,
        due_datetime TEXT,
        ringtone TEXT,
        reminder_offset INTEGER DEFAULT 0,
        completed INTEGER DEFAULT 0,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    ''')

    # Ensure ringtone/reminder columns exist on existing DBs (migration)
    # Robust migration for user_tasks: try ALTER TABLE, if that fails perform a copy-then-rename migration
    def ensure_column(conn, table, column_name, column_def):
        cur = conn.execute(f"PRAGMA table_info({table})")
        cols = [r[1] for r in cur.fetchall()]
        if column_name in cols:
            return
        try:
            conn.execute(f"ALTER TABLE {table} ADD COLUMN {column_def}")
            return
        except Exception:
            # fall through to table-copy migration
            pass

        # Table-copy migration: create a temp table with desired schema, copy data, drop old, rename.
        # We will reconstruct the desired full `user_tasks` schema here.
        print(f"Performing fallback migration to add column {column_name} on {table}")
        conn.execute('PRAGMA foreign_keys=off')
        conn.commit()
        # Read existing columns and data
        cur = conn.execute(f"PRAGMA table_info({table})")
        existing_cols = [r[1] for r in cur.fetchall()]

        # Define new schema for user_tasks (must match the CREATE TABLE above)
        conn.execute('''
            CREATE TABLE IF NOT EXISTS user_tasks_new (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                notes TEXT,
                due_datetime TEXT,
                ringtone TEXT,
                reminder_offset INTEGER DEFAULT 0,
                completed INTEGER DEFAULT 0,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        ''')

        # Copy data from old table to new table for shared columns
        common_cols = [c for c in ['id','user_id','title','notes','due_datetime','completed','created_at'] if c in existing_cols]
        common_cols_sql = ','.join(common_cols)
        if common_cols:
            conn.execute(f"INSERT INTO user_tasks_new ({common_cols_sql}) SELECT {common_cols_sql} FROM {table}")

        # Drop old table and rename new one
        conn.execute(f"DROP TABLE {table}")
        conn.execute("ALTER TABLE user_tasks_new RENAME TO user_tasks")
        conn.execute('PRAGMA foreign_keys=on')
        conn.commit()

    ensure_column(conn, 'user_tasks', 'ringtone', 'ringtone TEXT')
    ensure_column(conn, 'user_tasks', 'reminder_offset', 'reminder_offset INTEGER DEFAULT 0')

    # simple seed user (use current users table columns)
    try:
        c.execute("INSERT INTO users (username, password, name, height_cm, weight_kg, diet_type) VALUES (?, ?, ?, ?, ?, ?)",
                  ("testuser", generate_password_hash("test123"), "Test User", 170, 70, "Non-Veg"))
    except Exception:
        pass

    conn.commit()
    conn.close()
    print("Initialized database:", DB)

if __name__ == "__main__":
    init_db()