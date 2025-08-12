
# MER (ER diagram) and Normalization

Entities:
- Student (student_id, first_name, last_name, email, date_of_birth, created_at)
- Teacher (teacher_id, first_name, last_name, email)
- Course (course_id, code, name, credits, teacher_id)
- Enrollment (enrollment_id, student_id, course_id, grade, enrolled_at)

ASCII ER Diagram:

```
[Student] 1 ---< [Enrollment] >--- 1 [Course] --- N [Teacher]
 student_id (PK)       enrollment_id (PK)     course_id (PK)   teacher_id (PK)
 first_name            student_id (FK)        code (UNIQUE)    first_name
 last_name             course_id (FK)         name             last_name
 email (UNIQUE)        grade                  credits          email (UNIQUE)
 date_of_birth
```

Normalization justification:
- 1NF: All attributes atomic (no repeating groups). Each table has a primary key.
- 2NF: No partial dependencies — non-key attributes depend on the whole PK. For the many-to-many Enrollment, the PK is a surrogate `enrollment_id` and there is also a uniqueness constraint on (student_id, course_id).
- 3NF: No transitive dependencies — attributes depend only on the key. `Teacher` is separated from `Course` so teacher info is not repeated for every course row beyond `teacher_id` foreign key.

Constraints used:
- Unique constraints: `students.email`, `courses.code`, `teachers.email`.
- Foreign keys with ON DELETE CASCADE behavior for enrollments when student or course is removed (implemented carefully via SQLAlchemy and the DB).
- Composite uniqueness on (student_id, course_id) for enrollments to prevent duplicates.
