Student_Database = {
    "Alice" : ['art', 'math', 'science'],
    "Bob" : ['history', 'French', 'english'],
    "Charlie" : ['biology', 'chemistry', 'physics']
}
print(Student_Database)
Student_Database["Bob"].remove('history')
print(Student_Database['Bob'])
Student_Database["Charlie"].append('Computer Science')
print(Student_Database['Charlie'])
