import random

ending = "You guessed right!"
tries = 0

randomnumber = random.randint(1,20)

print("Guess a random number")

while True:
    try:
        guess = int(input())
        tries += 1
        if guess > randomnumber:
            print("Lower!")
        elif guess < randomnumber:
            print("Higher!")
        else:
            print(ending)
            print("You guessed",tries, "times!")
            break 
    except ValueError:
        print("Please type in a number!")   
        
   
