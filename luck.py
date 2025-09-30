import random


print("Guess any number between 1 and 100")

x=random.randint(1,100)
for i in range(7):
    y = int(input("Enter the number: "))
    if x==y:
        print("Congratulations")
        break

    elif x<y:
            print("Too high")

    elif x>y:
            print("Too Low")
else:
    print("The correct number is ",x)

