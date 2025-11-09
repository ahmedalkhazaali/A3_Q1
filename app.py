import os 
from dotenv import load_dotenv
import psycopg2 # creates connections and cursors, excecutes sql
import psycopg2.extras # has function DictCursor, found it usefull in keeping code easy to read

load_dotenv() #loads the env vars

#function to create the connection, grabbing the env vars from my .env file so now secrets are in the code
def get_con(): 

    #function to create the connection, grabbing the env vars from my .env file so now secrets are in the code
    return psycopg2.connect(host=os.getenv("PGHOST"),
        port=os.getenv("PGPORT"),
        dbname=os.getenv("PGDATABASE"),
        user=os.getenv("PGUSER"),
        password=os.getenv("PGPASSWORD"),  
)
GetStudentsQuery = "select * from students order by student_id;"

# first function, getting all students and printing them neatly
def getAllStudents():
    
    rows = []  # ensure rows exists even if something fails
    
    try: 
        with get_con() as con: #using with inorder to fully commit the code cleanly or rollback the transaction if error
            #getting a dict like row, easier to read, eg row['email'] instead of row[3] 
            with con.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur: 
                cur.execute(GetStudentsQuery)
                rows= cur.fetchall()

    except Exception as e: #generl fail check
        print("failed to display students")
        return
    
    print("\nSTUDENTS")
    print("-" * 72)
    for r in rows:
        print(f"{r['student_id']:>3} | {r['first_name']} {r['last_name']:<12} | {r['email']:<30} | {r['enrollment_date']}")
    print("-" * 72)

# query to add student and return their id, %s are the vars, psycopg2 will fill them in later. 
AddStudentStament = "Insert into students (first_name, last_name, email, enrollment_date) Values (%s, %s, %s, %s) returning student_id"

def addStudent(first_name, last_name, email, enrollment_date): 

    try: 
        with get_con() as con:
            with con.cursor() as cur:
                cur.execute(AddStudentStament, (first_name, last_name, email, enrollment_date)) # fills in vars and runs statement
                row = cur.fetchone() #fetches the tuple from the retuinring set 
                new_id = row[0] if row else None  # sets new id to first thing in the tuple, if row doesnt exist sets new id to none
                print(f"Added student_id={new_id}") #prints new id or nothing depending if row was valid or not. 
                return new_id
    except psycopg2.errors.UniqueViolation: #checking if email is unique 
        print("unable to add student, email is already in use")
    
    except Exception as e: #checking for other all other failures, eg incorrect enrollment date format. 
        print("failed to add student")

UpdateStudentEmailQuery = "update students set email = %s where student_id = %s returning email"
def updateStudentEmail(student_id, new_email): 
    try: 
        with get_con() as con:
            with con.cursor() as cur:
                cur.execute(UpdateStudentEmailQuery, (new_email,student_id)) # fills in vars and runs statement
                row = cur.fetchone()
                updated_email = row[0] if row else None
                print(f"update email of student {student_id} to {updated_email}") #prints new id or nothing depending if row was valid or not. 
                return updated_email
            
    except psycopg2.errors.UniqueViolation: #checking if email is unique 
        print("email is already in use")
    except Exception as e: #checking for other all other failures, eg incorrect enrollment date format. 
        print("incorrect inputs please try again")

deleteStudentQuery = "delete from students where student_id = %s returning student_id"
def deleteStudent(student_id):
    try: 
        with get_con() as con: 
            with con.cursor() as cur:
                cur.execute(deleteStudentQuery,(student_id,))  # fills in vars and runs statement
                row = cur.fetchone()
                deleted_id = row[0] if row else None
                if deleted_id:
                    print(f"deleted student_id={deleted_id}")
                else:
                    print(f"no student found with id={student_id}")
                
    except Exception as e: #checking for failures 
        print("failed to delete student, please try again")
    

if __name__ == "__main__":
    # 1) show initial rows
    getAllStudents()
    
    # 2) add a new student
    new_id = addStudent("Ahmed", "Al", "ahmed@example.com", "2024-09-01")
    
    # 3) update that student's email (only if insert worked)
    if new_id:
        updateStudentEmail(new_id, "ahmed.updated@example.com")
    
    # 4) delete a specific student (example: delete id 1 if it exists)
    deleteStudent(1)
    
    # 5) show final rows
    getAllStudents()
