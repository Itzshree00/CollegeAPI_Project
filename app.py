from flask import Flask, request, jsonify, render_template_string, redirect, url_for
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# Database connection
def get_db_connection():
    conn = sqlite3.connect('college.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create tables if not exist
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS teachers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            subject TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# ----------------- Home route -----------------
@app.route("/")
def home():
    # Simple homepage with links
    html = """
    <h1>College Database</h1>
    <ul>
        <li><a href="/students">Students</a></li>
        <li><a href="/courses">Courses</a></li>
        <li><a href="/teachers">Teachers</a></li>
    </ul>
    """
    return render_template_string(html)

# ----------------- Students -----------------
@app.route('/students', methods=['GET', 'POST'])
def students():
    conn = get_db_connection()
    cursor = conn.cursor()
    if request.method == 'POST':
        new_student = request.json.get('name')
        cursor.execute('INSERT INTO students (name) VALUES (?)', (new_student,))
        conn.commit()
        conn.close()
        return jsonify({"message": "Student added successfully"}), 201
    else:
        students = cursor.execute('SELECT * FROM students').fetchall()
        conn.close()
        html = """
        <h1>Students</h1>
        <ul>
        {% for student in students %}
            <li>{{ student['id'] }}: {{ student['name'] }}</li>
        {% endfor %}
        </ul>
        <a href="/">Back to Home</a>
        """
        return render_template_string(html, students=students)

# ----------------- Courses -----------------
@app.route('/courses', methods=['GET', 'POST'])
def courses():
    conn = get_db_connection()
    cursor = conn.cursor()
    if request.method == 'POST':
        new_course = request.json.get('title')
        cursor.execute('INSERT INTO courses (title) VALUES (?)', (new_course,))
        conn.commit()
        conn.close()
        return jsonify({"message": "Course added successfully"}), 201
    else:
        courses = cursor.execute('SELECT * FROM courses').fetchall()
        conn.close()
        html = """
        <h1>Courses</h1>
        <ul>
        {% for course in courses %}
            <li>{{ course['id'] }}: {{ course['title'] }}</li>
        {% endfor %}
        </ul>
        <a href="/">Back to Home</a>
        """
        return render_template_string(html, courses=courses)

# ----------------- Teachers -----------------
@app.route('/teachers', methods=['GET', 'POST'])
def teachers():
    conn = get_db_connection()
    cursor = conn.cursor()
    if request.method == 'POST':
        data = request.json
        cursor.execute('INSERT INTO teachers (name, subject) VALUES (?, ?)',
                       (data['name'], data['subject']))
        conn.commit()
        conn.close()
        return jsonify({"message": "Teacher added successfully"}), 201
    else:
        teachers = cursor.execute('SELECT * FROM teachers').fetchall()
        conn.close()
        html = """
        <h1>Teachers</h1>
        <ul>
        {% for teacher in teachers %}
            <li>{{ teacher['id'] }}: {{ teacher['name'] }} - {{ teacher['subject'] }}</li>
        {% endfor %}
        </ul>
        <a href="/">Back to Home</a>
        """
        return render_template_string(html, teachers=teachers)

if __name__ == "__main__":
    app.run(debug=True)