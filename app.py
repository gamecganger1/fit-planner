# app.py
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, g
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os

DB = "fitness.db"
SECRET_KEY = "replace_with_a_strong_secret_key"

app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY
app.config['DATABASE'] = DB

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(app.config['DATABASE'])
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def query_db(query, args=(), one=False):
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

def execute_db(query, args=()):
    db = get_db()
    cur = db.execute(query, args)
    db.commit()
    return cur.lastrowid

# ---------- AUTH ----------
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == "POST":
        username = request.form['username'].strip()
        password = request.form['password']
        fullname = request.form.get('fullname', '')
        try:
            hashed = generate_password_hash(password)
            # Try inserting into the current schema. Some DBs may have `name` column, others `fullname`.
            try:
                execute_db("INSERT INTO users (username, password, name) VALUES (?, ?, ?)",
                           (username, hashed, fullname))
            except Exception:
                # Fallback to older schema using `fullname` column
                execute_db("INSERT INTO users (username, password, fullname) VALUES (?, ?, ?)",
                           (username, hashed, fullname))
            return redirect(url_for('login'))
        except Exception as e:
            # Show a clearer error in dev: log exception and show message
            print('Register error:', e)
            return render_template('register.html', error="Username already taken or invalid.")
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        username = request.form['username'].strip()
        password = request.form['password']
        user = query_db("SELECT * FROM users WHERE username = ?", (username,), one=True)
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            return redirect(url_for('dashboard'))
        return render_template('login.html', error="Invalid username or password.")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

# ---------- PAGES ----------
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    uid = session['user_id']
    # fetch today's calories and workouts summary
    today = datetime.now().strftime("%Y-%m-%d")
    diet_rows = query_db("SELECT SUM(calories) as total_cal FROM diet_entries WHERE user_id=? AND date=?", (uid, today), one=True)
    cal_total = diet_rows['total_cal'] if diet_rows and diet_rows['total_cal'] is not None else 0
    workout_rows = query_db("SELECT SUM(calories_burned) as burned FROM workout_entries WHERE user_id=? AND date=?", (uid, today), one=True)
    burned = workout_rows['burned'] if workout_rows and workout_rows['burned'] is not None else 0
    return render_template('dashboard.html', total_cal=cal_total, burned=burned)

@app.route('/diet')
def diet():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('diet_enhanced.html')

@app.route('/workout')
def workout():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('workout.html')

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    # Get user profile data
    user = query_db("SELECT * FROM users WHERE id = ?", (session['user_id'],), one=True)
    
    # Get user goals
    goals = query_db("SELECT goal FROM user_goals WHERE user_id = ?", (session['user_id'],))
    user_goals = [g['goal'] for g in goals] if goals else []
    # Ensure created_at is formatted for the template (sqlite returns string)
    join_date_display = None
    try:
        if user and user.get('created_at'):
            # created_at stored as 'YYYY-MM-DD HH:MM:SS' usually
            try:
                dt = datetime.strptime(user['created_at'], "%Y-%m-%d %H:%M:%S")
            except Exception:
                # fallback: try date only or leave as string
                try:
                    dt = datetime.strptime(user['created_at'], "%Y-%m-%d")
                except Exception:
                    dt = None
            if dt:
                join_date_display = dt.strftime('%B %Y')
            else:
                join_date_display = str(user['created_at'])
    except Exception:
        join_date_display = None

    return render_template('profile_enhanced.html', user=user, user_goals=user_goals, join_date_display=join_date_display)

# ---------- PROFILE APIS ----------
# Consolidated profile API is defined below. Removed older duplicate handler to avoid endpoint collision.

# Profile APIs
@app.route('/api/update_profile', methods=['POST'])
def update_profile():
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        data = request.json
        db = get_db()
        
        # Update user profile
        db.execute("""
            UPDATE users SET 
            name = ?,
            age = ?,
            gender = ?,
            height_cm = ?,
            weight_kg = ?,
            activity_level = ?,
            target_weight_kg = ?,
            weekly_goal = ?,
            diet_type = ?,
            has_gym = ?
            WHERE id = ?
        """, (
            data.get('name'),
            data.get('age'),
            data.get('gender'),
            data.get('height_cm'),
            data.get('weight_kg'),
            data.get('activity_level'),
            data.get('target_weight_kg'),
            data.get('weekly_goal'),
            data.get('diet_type'),
            int(data.get('has_gym', False)),
            session['user_id']
        ))
        
        # Update goals
        # First, remove existing goals
        db.execute("DELETE FROM user_goals WHERE user_id = ?", (session['user_id'],))
        
        # Then insert new goals
        goals = data.get('goals', [])
        for goal in goals:
            db.execute(
                "INSERT INTO user_goals (user_id, goal) VALUES (?, ?)",
                (session['user_id'], goal)
            )
        
        db.commit()
        return jsonify({'message': 'Profile updated successfully'})
    except Exception as e:
        print(e)
        return jsonify({'error': 'Failed to update profile'}), 500

@app.route('/api/upload_profile_pic', methods=['POST'])
def upload_profile_pic():
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    if 'profile_pic' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
        
    file = request.files['profile_pic']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
        
    if file:
        # Create uploads directory if it doesn't exist
        upload_dir = os.path.join(app.static_folder, 'uploads')
        if not os.path.exists(upload_dir):
            os.makedirs(upload_dir)
            
        # Save file with unique name
        filename = f"profile_{session['user_id']}_{datetime.now().strftime('%Y%m%d%H%M%S')}.jpg"
        file_path = os.path.join(upload_dir, filename)
        file.save(file_path)
        
        # Update database with new profile picture URL
        url = f'/static/uploads/{filename}'
        execute_db("UPDATE users SET profile_pic = ? WHERE id = ?", (url, session['user_id']))
        
        return jsonify({'url': url})
    
    return jsonify({'error': 'Failed to upload file'}), 500

@app.route('/bmi')
def bmi():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user = query_db("SELECT * FROM users WHERE id=?",(session['user_id'],), one=True)
    return render_template('bmi.html', user=user)

@app.route('/progress')
def progress():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user = query_db("SELECT * FROM users WHERE id=?", (session['user_id'],), one=True)
    return render_template('progress.html', user=user)


@app.route('/api/add_todo', methods=['POST'])
def add_todo():
    if 'user_id' not in session:
        return jsonify({'error': 'unauthenticated'}), 401
    data = request.json
    title = data.get('title')
    notes = data.get('notes')
    due = data.get('due_datetime')
    ringtone = data.get('ringtone')
    reminder_offset = int(data.get('reminder_offset') or 0)
    if not title:
        return jsonify({'error': 'Missing title'}), 400
    execute_db("INSERT INTO user_tasks (user_id, title, notes, due_datetime, ringtone, reminder_offset) VALUES (?,?,?,?,?,?)",
               (session['user_id'], title, notes, due, ringtone, reminder_offset))
    return jsonify({'status': 'ok'})


@app.route('/api/get_todos', methods=['GET'])
def get_todos():
    if 'user_id' not in session:
        return jsonify({'error': 'unauthenticated'}), 401
    rows = query_db("SELECT * FROM user_tasks WHERE user_id=? ORDER BY completed ASC, due_datetime IS NULL, due_datetime ASC, created_at DESC",
                    (session['user_id'],))
    return jsonify([dict(r) for r in rows])


@app.route('/api/update_todo', methods=['POST'])
def update_todo():
    if 'user_id' not in session:
        return jsonify({'error': 'unauthenticated'}), 401
    data = request.json
    tid = data.get('id')
    if not tid:
        return jsonify({'error': 'Missing id'}), 400
    # allow updating title, notes, due_datetime, completed, ringtone, reminder_offset
    execute_db("UPDATE user_tasks SET title=?, notes=?, due_datetime=?, completed=?, ringtone=?, reminder_offset=? WHERE id=? AND user_id=?",
               (data.get('title'), data.get('notes'), data.get('due_datetime'), int(bool(data.get('completed'))), data.get('ringtone'), int(data.get('reminder_offset') or 0), tid, session['user_id']))
    return jsonify({'status': 'ok'})


@app.route('/api/delete_todo', methods=['POST'])
def delete_todo():
    if 'user_id' not in session:
        return jsonify({'error': 'unauthenticated'}), 401
    data = request.json
    tid = data.get('id')
    if not tid:
        return jsonify({'error': 'Missing id'}), 400
    execute_db("DELETE FROM user_tasks WHERE id=? AND user_id=?", (tid, session['user_id']))
    return jsonify({'status': 'ok'})


@app.route('/api/upload_ringtone', methods=['POST'])
def upload_ringtone():
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    if 'ringtone' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    f = request.files['ringtone']
    if f.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    upload_dir = os.path.join(app.static_folder, 'uploads', 'ringtones')
    if not os.path.exists(upload_dir):
        os.makedirs(upload_dir)
    # sanitize filename minimally
    filename = f"ring_{session['user_id']}_{datetime.now().strftime('%Y%m%d%H%M%S')}_{f.filename}"
    file_path = os.path.join(upload_dir, filename)
    f.save(file_path)
    return jsonify({'filename': filename, 'url': f'/static/uploads/ringtones/{filename}'})


@app.route('/api/list_ringtones', methods=['GET'])
def list_ringtones():
    dir_path = os.path.join(app.static_folder, 'uploads', 'ringtones')
    if not os.path.exists(dir_path):
        return jsonify([])
    files = []
    for fn in os.listdir(dir_path):
        if fn.startswith('.'): continue
        files.append({'filename': fn, 'url': f'/static/uploads/ringtones/{fn}'})
    return jsonify(files)



@app.route('/about')
def about():
    return render_template('about.html')

# ---------- API endpoints ----------
@app.route('/api/add_diet', methods=['GET', 'POST'])
def add_diet():
    if 'user_id' not in session:
        return jsonify({"error":"unauthenticated"}), 401
    data = request.json
    user_id = session['user_id']
    date = data.get('date') or datetime.now().strftime("%Y-%m-%d")
    meal = data.get('meal')
    item = data.get('item')
    calories = float(data.get('calories') or 0)
    protein = float(data.get('protein') or 0)
    fat = float(data.get('fat') or 0)
    carbs = float(data.get('carbs') or 0)
    execute_db("""INSERT INTO diet_entries (user_id, date, meal, item, calories, protein, fat, carbs)
                  VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
               (user_id, date, meal, item, calories, protein, fat, carbs))
    return jsonify({"status":"ok"})

@app.route('/api/get_diet', methods=['GET', 'POST'])
def get_diet():
    if 'user_id' not in session:
        return jsonify({"error":"unauthenticated"}),401
    date = request.args.get('date') or datetime.now().strftime("%Y-%m-%d")
    rows = query_db("SELECT * FROM diet_entries WHERE user_id=? AND date=? ORDER BY created_at DESC", (session['user_id'], date))
    result = [dict(r) for r in rows]
    return jsonify(result)

@app.route('/api/add_workout', methods=['GET', 'POST'])
def add_workout():
    if 'user_id' not in session:
        return jsonify({"error":"unauthenticated"}),401
    data = request.json
    user_id = session['user_id']
    date = data.get('date') or datetime.now().strftime("%Y-%m-%d")
    exercise = data.get('exercise')
    duration = float(data.get('duration') or 0)
    calories_burned = float(data.get('calories') or 0)
    execute_db("""INSERT INTO workout_entries (user_id, date, exercise, duration_min, calories_burned, completed)
                  VALUES (?, ?, ?, ?, ?, ?)""",
               (user_id, date, exercise, duration, calories_burned, 0))
    return jsonify({"status":"ok"})

@app.route('/api/get_workouts', methods=['GET', 'POST'])
def get_workouts():
    if 'user_id' not in session:
        return jsonify({"error":"unauthenticated"}),401
    date = request.args.get('date') or datetime.now().strftime("%Y-%m-%d")
    rows = query_db("SELECT * FROM workout_entries WHERE user_id=? AND date=? ORDER BY created_at DESC", (session['user_id'], date))
    result = [dict(r) for r in rows]
    return jsonify(result)

@app.route('/api/complete_workout/<int:wid>', methods=['GET', 'POST'])
def complete_workout(wid):
    if 'user_id' not in session:
        return jsonify({"error":"unauthenticated"}),401
    execute_db("UPDATE workout_entries SET completed=1 WHERE id=? AND user_id=?", (wid, session['user_id']))
    return jsonify({"status":"ok"})

# Run
if __name__ == "__main__":
    # create DB if missing
    if not os.path.exists(app.config['DATABASE']):
        print("Database not found. Run init_db.py first or run python init_db.py")
    app.run(debug=True)