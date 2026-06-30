import random
secret=random.randint(1,100)

for i in range(10):
    guess = int(input("Guess the number: "))

    if guess == secret:
        print("Correct!")
        break
    elif guess < secret:
        print("Too Low")
    else:
        print("Too High")
else:
    print("You Lost!")
