import csv
import random

filename = "studentmarks.csv"
subjects = ["roll_number", "physics", "chemistry", "maths"]

students = []

for roll_number in range(1, 101):

    marks = {
        "physics": random.randint(20, 100),
        "chemistry": random.randint(25, 100),
        "maths": random.randint(30, 100)
    }
    
    students.append([roll_number, marks["physics"], marks["chemistry"], marks["maths"]])

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Roll"] + subjects) 
        writer.writerows(students)