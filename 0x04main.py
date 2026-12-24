Student_Database = {
    "Alice" : ['Math', 'English', 'Biology', 'Computer-science'],
    "Bob" : ['history', 'Physics'],
    "Charlie" : ['Economics']
}
print(Student_Database)
Student_Database["Alice"].remove('Computer-science')
print(Student_Database['Alice'])
Student_Database["Charlie"].append('Chemistry')
print(Student_Database['Charlie'])
