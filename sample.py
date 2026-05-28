



import mysql.connector
db = mysql.connector.connect(
    use_pure=True,
    host="localhost",
    user="root",
    password="bhanu@16",
    database="lms_dd"
)
cursor = db.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS students (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100), course VARCHAR(100))")

def add_record():
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    cursor.execute("INSERT INTO students (name, course) VALUES (%s, %s)", (name, course))
    db.commit()
    print(">>> RECORD ADDED SUCCESSFULLY!")

def delete_record():
    sid = input("Enter Student ID to delete: ")
    cursor.execute("DELETE FROM students WHERE id = %s", (sid,))
    db.commit()
    print(f">>> RECORD ID {sid} DELETED SUCCESSFULLY!")

def update_record():
    sid = input("Enter Student ID to update: ")
    new_course = input("Enter New Course: ")
    cursor.execute("UPDATE students SET course = %s WHERE id = %s", (new_course, sid))
    db.commit()
    print(f">>> RECORD ID {sid} UPDATED SUCCESSFULLY!")

def show_records():
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)

while True:
    print("\n--- LMS TERMINAL ---")
    print("1. Add  2. Update  3. Delete  4. Show  5. Exit")
    choice = input("Select Option: ")

    if choice == '1': add_record()
    elif choice == '2': update_record()
    elif choice == '3': delete_record()
    elif choice == '4': show_records()
    elif choice == '5': break
    else: print("Invalid Choice")

db.close()

