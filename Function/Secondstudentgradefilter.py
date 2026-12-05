student=[]
number=int(input("Enter the number of students: "))
def secondstudentgradefilter(student):
    for i in range(number):
        name=input("Enter the name of student: ")
        grade=float(input("Enter the grade of student: "))
        student.append([name,grade])
    student.sort(key=lambda x:x[1])
    print("The second lowest grade is:",student[1][1])
    print("The students with the second lowest grade are:")
    for i in range(len(student)):
        if student[i][1]==student[1][1]:
            print(student[i][0])
secondstudentgradefilter(student)