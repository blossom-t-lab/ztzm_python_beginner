Student_Database = {
    "Elizabeth" : ['art', 'math', 'science'],
    "Jacob" : ['history', 'French', 'english'],
    "Blossom" : ['biology', 'chemistry', 'physics']
}
print(Student_Database)
Student_Database["Jacob"].remove('history')
print(Student_Database['Jacob'])
Student_Database["Blossom"].append('Computer Science')
print(Student_Database['Blossom'])
