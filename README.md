
This is a console app that connects to PostgreSQL and performs CRUD operations on a `students` table.

1. Schema & Seed Data
- Defined in schema.sql using CREATE TABLE IF NOT EXISTS.

2. Project Structure
- app.py           : DB connection + CRUD functions + demo calls
- schema.sql       : Table creation + initial data
- requirements.txt : Python dependencies
- .env.example     : Example DB config (no secrets)
- .gitignore       : Ignores .venv and .env
- .env, .venv/     : Local only (not committed)

3. Setup
- install Python 3.x and PostgreSQL.
- create and activate a virtual environment.
- pip install -r requirements.txt
- create a database 
- run schema.sql against that database.
- create .env with PGHOST, PGPORT, PGDATABASE, PGUSER, PGPASSWORD.
- run python app.py

4. Functions (in app.py)
- get_con() : creates a PostgreSQL connection using .env values.
- getAllStudents() :
    SELECT * FROM students ORDER BY student_id;
    Prints all students.
- addStudent(first_name, last_name, email, enrollment_date) :
    INSERT ... RETURNING student_id;
    Prints/returns new id; handles UNIQUE(email).
- updateStudentEmail(student_id, new_email) :
    UPDATE ... WHERE student_id = %s RETURNING email;
    Prints/returns updated email; handles missing id & UNIQUE(email).
- deleteStudent(student_id) :
    DELETE ... WHERE student_id = %s RETURNING student_id;
    Prints if deleted or not found.

All functions use context managers (with get_con() as con, with con.cursor()) so successful operations commit and errors roll back. These functions are explained more in the demo video provided below. 

5. Demo video link: https://youtu.be/cz4fA-DT0wA




