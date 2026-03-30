import csv

def student_login():
    student_id = input("enter student id: ")
    password = input("Enter Password: ")

    with open("students.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header

        for row in reader:
            if row[0] == student_id and row[2] == password:
                print("Login Successful!")
                return student_id

    print("Invalid Login!")
    return None


# Run login first
logged_student = student_login()

if logged_student is None:
    print("Exiting system...")
    exit()

print("Welcome Student:", logged_student)
# Assume this function already exists in your project
def recognize_face():
    # Your face recognition code here
    # It should return student_id when recognized
    # Example:
    recognized_id = "102"   # Replace this with your real face recognition output
    return recognized_id
recognized_student = recognize_face()

if recognized_student == logged_student:
    print("Face Verified ✅")
    face_verified = True
else:
    print("Face does not match logged student ❌")
    face_verified = False
    exit()
