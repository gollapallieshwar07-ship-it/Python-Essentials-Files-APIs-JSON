import csv
import json
import requests
# Function to calculate student results
def calculate_result(marks):

    total = sum(marks)

    percentage = total / len(marks)

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "F"

    return total, percentage, grade
# Function to read student records
def process_students(filename):

    students = []

    with open(filename, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            marks = [
                int(row["python"]),
                int(row["dbms"]),
                int(row["maths"])
            ]

            total, percentage, grade = calculate_result(marks)

            student = {
                "id": int(row["id"]),
                "name": row["name"],
                "marks": marks,
                "total": total,
                "percentage": round(percentage, 2),
                "grade": grade
            }

            students.append(student)

    return students
# Function to fetch data from API
def fetch_student_data(student_id):

    url = f"https://jsonplaceholder.typicode.com/users/{student_id}"

    try:
        response = requests.get(url, timeout=10)

        response.raise_for_status()

        data = response.json()

        return {
            "email": data["email"],
            "city": data["address"]["city"],
            "company": data["company"]["name"]
        }

    except requests.RequestException:
        return {
            "email": "Not available",
            "city": "Not available",
            "company": "Not available"
        }
    # Function to combine student and API data
def combine_data(students):

    for student in students:

        student_id = student["id"]

        extra_data = fetch_student_data(student_id)

        student["supplementary_data"] = extra_data

    return students
# Function to save results in JSON
def save_results(students, filename):

    with open(filename, "w") as file:

        json.dump(students, file, indent=4)

    print("Results saved successfully!")
    # Main program
if __name__ == "__main__":

    student_list = process_students("students.csv")

    student_list = combine_data(student_list)

    save_results(student_list, "student_results.json")

    print("Student records processed successfully!")