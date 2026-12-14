print ("program started")

import random
from faker import Faker
fake = Faker()

def generate_student(student_ID: int) -> dict:
    return{"ID": student_ID,
           "first_name": fake.first_name(),
           "last_name": fake.last_name(),
           "age": random.randint (18, 80)}

def generate_students(count: int) -> list[dict]:
    students = []

    for i in range(1, 1 + count):
        students.append(generate_student(i))

    return students

print(generate_student(2))

for student in generate_students(3):
    print(student)

print("program ended")




