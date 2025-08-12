from models import db, init_db, Student, Teacher, Course, Enrollment
from flask import Flask
import os

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///school.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

with app.app_context():
    # remove old DB for a fresh start (optional)
    if os.path.exists("school.db"):
        os.remove("school.db")
    init_db()
    # Sample teachers
    t1 = Teacher(first_name="Ana", last_name="Lopez", email="ana.lopez@example.com")
    t2 = Teacher(first_name="Miguel", last_name="Suarez", email="miguel.suarez@example.com")
    db.session.add_all([t1, t2])
    db.session.commit()
    # Sample courses
    c1 = Course(code="MAT101", name="Mathematics I", credits=3, teacher_id=t1.id)
    c2 = Course(code="FIS101", name="Physics I", credits=4, teacher_id=t2.id)
    db.session.add_all([c1, c2])
    db.session.commit()
    # Sample students
    s1 = Student(first_name="Juan", last_name="Perez", email="juan.perez@example.com", date_of_birth="2004-05-10")
    s2 = Student(first_name="Luisa", last_name="Gomez", email="luisa.gomez@example.com", date_of_birth="2005-02-20")
    db.session.add_all([s1, s2])
    db.session.commit()
    # Sample enrollments
    e1 = Enrollment(student_id=s1.id, course_id=c1.id, grade="A")
    e2 = Enrollment(student_id=s2.id, course_id=c2.id, grade="B")
    db.session.add_all([e1, e2])
    db.session.commit()
    print("Initialized database with sample data: school.db")
