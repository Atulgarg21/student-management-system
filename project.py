student={}
while True:
    print("\n ------student Manager App")
    print("1. Add student")
    print("2. view student")
    print("1. check result")
    print("1. Add student")
    print(" 4 Exit")

    choice=input("enter you choice: ")
    #add student 
    if choice=="1":
        name =input("enter Student name :")
        marks=int(input("enter the marks"))
        student[name]=marks
        #rahul=20
        print(f"{name} successfully added!")


    #view student 
    elif choice=="2":
        if not student:
            print("no student is found")
        else:
            for name,marks in student.items():
                print(name,":",marks)


     #check result
    elif choice =="3":
        name=input("enter student name:")
        if name in student:
            marks=student [name]
            if marks>=40:
                 print("pass")
            else:
                print("fail")
        else:
            print("student not found!")


    elif choice=="4":
        print("existing....") 
        break

    else:
        print("invalid!!!!!")
    



                               
