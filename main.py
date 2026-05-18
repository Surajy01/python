import json

all_institutes=[]

num_institutes=int(input("Enter number of institutes: "))

for i in range(num_institutes):
    print(f"\nEnter details for Institute {i + 1}")

    institute_name=input("Enter institute name: ")
    city=input("Enter city name: ")
    num_students=int(input("Enter number of students: "))

    students=[]

    for j in range(num_students):
        print(f"\nEnter details for Student {j + 1}")

        student={
            "id": int(input("Enter student id: ")),
            "name": input("Enter student name: "),
            "age": int(input("Enter student age: ")),
            "course": input("Enter course name: "),
            "skills": input("Enter skills separated by comma: ").split(",")
        }

        students.append(student)

    institute_data={
        "institute_name": institute_name,
        "city": city,
        "students": students
    }

    all_institutes.append(institute_data)

with open("institutes.json", "w") as file:
    json.dump(all_institutes, file, indent=4)

print("\nData stored successfully in institutes.json")