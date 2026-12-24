Student_Database = {
    "Alice": ["Math", "English", "Biology"],
    "Bob": ["History", "Physics"],
    "Charlie": ["Economics", "Chemistry", "Math"]
}


Student_Database["Alice"].append("Computer Science")
Student_Database["Charlie"].remove("Chemistry")
for student_name, courses in Student_Database.items():
    print(f"Student: {student_name}")
    print(f"Courses: {', '.join(courses)}")
    print("---")
