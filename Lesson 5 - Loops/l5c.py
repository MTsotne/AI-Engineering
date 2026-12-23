from random import randrange 

secretNumber = (randrange(1, 100))
attempts = 5
print(secretNumber)

while attempts > 0:
    userNumber = int(input("Guess the number: "))

    if userNumber > secretNumber:
        attempts -= 1
        print(f"Your number is higher, you have {attempts} attempts remaining")
    elif userNumber < secretNumber:
        attempts -= 1
        print(f"Your number is lower, you have {attempts} attempts remaining")
    elif userNumber == secretNumber:
            print("It is correct")
            break
else:
    print("You are out of attempts, better luck next time")
