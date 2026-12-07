students=[]
student_id=input("Enter Student ID: ")
name=input("Enter Student Name: ")
marks=float(input("Enter Marks: "))
student={"id" : student_id,"name" : name,"marks" : marks}
students.append(student)
print("Student added successfully!")
print(students)
