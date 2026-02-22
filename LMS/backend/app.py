from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ---------------- MODELS ----------------

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    role = db.Column(db.String(50))  # student or instructor

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    instructor = db.Column(db.String(100))

class Enrollment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(100))
    course_title = db.Column(db.String(200))

# ---------------- ROUTES ----------------

@app.route('/')
def home():
    return "LMS Backend Running Successfully 🚀"

# Register User
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    user = User(name=data['name'], role=data['role'])
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "User Registered Successfully"})

# Create Course
@app.route('/create-course', methods=['POST'])
def create_course():
    data = request.json
    course = Course(title=data['title'], instructor=data['instructor'])
    db.session.add(course)
    db.session.commit()
    return jsonify({"message": "Course Created Successfully"})

# Enroll Student
@app.route('/enroll', methods=['POST'])
def enroll():
    data = request.json
    enrollment = Enrollment(
        student_name=data['student_name'],
        course_title=data['course_title']
    )
    db.session.add(enrollment)
    db.session.commit()
    return jsonify({"message": "Student Enrolled Successfully"})

# View Courses
@app.route('/courses', methods=['GET'])
def get_courses():
    courses = Course.query.all()
    result = []
    for c in courses:
        result.append({
            "title": c.title,
            "instructor": c.instructor
        })
    return jsonify(result)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)