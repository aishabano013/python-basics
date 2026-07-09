#for_loop

for i in range(1, 6):
    print(i)

#while_loop

count = 1

while count <= 5:
    print(count)
    count += 1
    
#multiplication_table
print("for multiplication table")

num = int(input())

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

#factorial
print("for factorial")

num = int(input("enter the number:"))

fact = 1

for i in range(1, num + 1):
    fact *= i

print(fact)
