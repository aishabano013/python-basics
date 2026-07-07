


while True:
    print("----Student Data----")
    print("press 1 to add data")
    print("press 2 to read data")
    print("press 3 to exit")
    

    ch=int(input("enter your choice:"))

    if ch==1:
        name=str(input("Name:"))
        roll=int(input("Rollno.:"))
        age=int(input("Age:"))         
        marks=int(input("Marks:"))

        file=open("student.txt","a")
        file.write(f"{name},{roll},{age},{marks}\n")
        file.close()

        print("Data added successfully!")

            
    elif ch==2:
        file=open("student.txt","r")

        print("----student Data----")

        for line in file:
            
            data = line.strip().split(",")

            print("Name :", data[0])
            print("Roll :", data[1])
            print("Age  :", data[2])
            print("Marks:", data[3])
            print("-------------------")
        file.close()

    elif ch==3:
        break

    else:
        print("!!!invalid choice!!!")

 
        
        
    
