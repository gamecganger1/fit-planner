# Fitness Dashboard — Local Development

**Project:** A small Flask-based personal fitness tracker with diet/workout logging, profile management, a To-Do / alarms feature with ringtone support, and progress charts.

**Contents:**
- `app.py` — Flask application and API endpoints
- `init_db.py` — DB initialization and lightweight migrations (SQLite)
- `templates/` — Jinja2 HTML templates (including `profile_enhanced.html`)
- `static/` — static assets (`css`, `js`, `uploads/`, `uploads/ringtones/`)
- `fitness.db` — SQLite database (created by `init_db.py`)

**Prerequisites**
- Python 3.8+ installed
- Recommended: create and use a virtual environment

**Quick setup (PowerShell)**

1. Create and activate virtualenv

```powershell
python -m venv venv
.\venv\Scripts\Activate
```

2. Install minimal dependencies

```powershell
pip install Flask
```

(There is no pinned `requirements.txt` in the repo; install additional packages as needed.)

3. Initialize the database and run migrations

```powershell
python init_db.py
```

This script will create `fitness.db` and ensure required tables/columns exist (including `user_tasks.ringtone` and `user_tasks.reminder_offset`).

4. Start the app

```powershell
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

**Important directories**
- Uploads (profile pics and ringtones): `static/uploads/`
- Ringtones: `static/uploads/ringtones/`

Make sure the Flask process can write to these paths. The app attempts to create the directories when needed.

**Key pages & usage**
- Home / login / register: `http://127.0.0.1:5000/`
- Dashboard: `http://127.0.0.1:5000/dashboard`
- Profile (To-Do & Alarms): `http://127.0.0.1:5000/profile`
- Diet & Workout pages: `http://127.0.0.1:5000/diet` and `/workout`

**To-Do / Alarms (features)**
- Add tasks with title, optional notes, due datetime
- Choose an uploaded ringtone or upload a new one when creating a task
- Set `reminder_offset` (minutes before the due datetime the reminder should trigger)
- When the reminder triggers (client-side), the app will show a browser Notification (if allowed) and play the ringtone audio.

Note: Reminders/alarms are client-side only (they use `setTimeout` and the Notification API). If the browser is closed, reminders will not fire. For persistent reminders, a server-side scheduler or Push API + Service Worker would be required.

**Important API endpoints**
- `POST /api/add_todo` — Create todo
  - JSON fields: `title` (required), `notes`, `due_datetime` (ISO string), `ringtone` (filename or URL), `reminder_offset` (integer minutes)
- `GET /api/get_todos` — List todos for current user
- `POST /api/update_todo` — Update a todo (fields: `id`, `title`, `notes`, `due_datetime`, `completed`, `ringtone`, `reminder_offset`)
- `POST /api/delete_todo` — Delete a todo (`id`)
- `POST /api/upload_ringtone` — Upload an audio file
  - Form field name: `ringtone` (multipart/form-data)
  - Response: JSON `{ filename, url }` — files saved to `/static/uploads/ringtones/`
- `GET /api/list_ringtones` — Lists ringtones (returns objects with `filename` and `url`)

Other useful endpoints
- `POST /api/add_diet` — add diet entry (calories, protein, fat, carbs), used by diet page
- `GET /api/get_diet` — fetch diet entries
- `POST /api/add_workout` — add workout entry
- `GET /api/get_workouts` — fetch workouts

**Testing To-Do & Ringtone (quick)**
1. Start the server (`python app.py`) and log in.
2. Go to your Profile page (`/profile`).
3. In To-Do form:
   - Enter a title, set a due datetime a minute or two in the future.
   - Either choose a ringtone from the dropdown (populated from `static/uploads/ringtones/`) or upload a small audio file (wav/mp3) via the file input.
   - Set `Remind before` to `0` or `1` minute.
   - Submit.
4. Allow notifications when the browser prompts.
5. Keep the browser tab open — the app will show a Notification and attempt to play the ringtone at the scheduled time.

If a server 500 error occurs when adding a todo, verify the DB schema contains `ringtone` and `reminder_offset` for `user_tasks`:

```powershell
python - <<'PY'
import sqlite3
conn=sqlite3.connect('fitness.db')
print([r[1] for r in conn.execute("PRAGMA table_info(user_tasks)")])
conn.close()
PY
```

**Known limitations**
- Alarms are client-side only; they won't fire if the browser is closed.
- Ringtone playback may be blocked by browser autoplay policies until the user interacts with the page.
- The UI uses simple prompt-based editing for tasks; it can be improved to a modal-based editor.

**Next improvements (ideas)**
- Add Service Worker + Push API for persistent push notifications (requires HTTPS and user permissions).
- Server-side scheduler to send emails/SMS or push messages if you want reminders when the browser is closed.
- Add ringtone preview and a nicer task edit modal with fields for ringtone selection and reminder offset.

If you'd like, I can implement any of the items above; tell me which one to prioritize.
