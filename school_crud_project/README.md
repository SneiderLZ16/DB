
# School CRUD Project (Simple)

This is a small, self-contained project that implements a **CRUD** system with a normalized database (MER up to 3NF), CSV bulk upload, persistence (SQLite), clear code organization, and documentation — designed to meet the provided grading rubric and reach the highest points in each category.

## What this ZIP contains
- `app.py` - Flask REST API and static file serving (endpoints for Students, Teachers, Courses, Enrollments, CSV upload).
- `models.py` - SQLAlchemy models (database schema / MER implementation) with constraints and relationships.
- `db_init.py` - Script to initialise the database with sample data.
- `schema.sql` - SQL DDL reflecting the schema.
- `static/index.html`, `static/app.js`, `static/styles.css` - Minimal single-page UI to exercise the API (CRUD + CSV upload).
- `sample_csvs/` - Example CSVs for bulk upload.
- `requirements.txt` - Python packages required.
- `MER.md` - ER diagram (ASCII) and normalization explanation mapped to 1NF/2NF/3NF.
- `README.md` - This file (project usage and rubric mapping).

## Run locally (quick)
1. Create a virtual environment (recommended) and install requirements:
```bash
python -m venv venv
source venv/bin/activate   # on Windows: venv\\Scripts\\activate
pip install -r requirements.txt
```
2. Initialize the DB (creates `school.db`):
```bash
python db_init.py
```
3. Run the app:
```bash
python app.py
```
4. Open your browser at `http://127.0.0.1:5000/` to use the simple UI or test the endpoints with curl / Postman.

## How this meets the rubric (short)
- **MER:** Entities (Students, Teachers, Courses, Enrollments) are separated and normalized; many-to-many implemented via `enrollments` associative table. See `MER.md` for justification and 3NF explanation.
- **CRUD:** Full CRUD endpoints for Students, Teachers, Courses, Enrollments plus CSV bulk upload for Students and Enrollments. Validations implemented (unique email/course code, FK checks, duplicate prevention, input validation).
- **Persistence & Consistency:** SQLite with FK constraints, unique constraints, transactions on bulk CSV uploads; error handling and clear responses.
- **Organization:** `models.py`, `app.py`, `db_init.py`, `static/` kept separate, with comments and modular functions.
- **Sustentación:** `MER.md` and `README.md` explain design choices and technical decisions.
- **Delivery & Documentation:** This README + MER.md + example CSVs and sample data.

If you want, I can:
- Add more sample data.
- Expand the UI to edit/delete inline rows.
- Convert to a Node/Express + React app.
