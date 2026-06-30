
print("enter 1 to check positive negative")
print("enter 2 ro check even or odd")
print("enter 3 to check largest")

choice=int(input("enter your choice:"))

if choice==1:
    #positive_negative
    num = int(input("Enter number: "))

    if num > 0:
        print("Positive")
    elif num < 0:
        print("Negative")
    else:
        print("Zero")
        
elif choice==2:
   #even_odd
    number = int(input("enter the number:"))

    if number % 2 == 0:
        print("Even")
    else:
        print("Odd")
    
elif choice==3:
    #largest
    
    a = int(input("enter the number:"))
    b = int(input("enter the number:"))

    if a > b:
        print(a,"is larger than",b)
    else:
        print(b,"is larger than",a)
    
   
else:
    print("invalid choice")
             




    
