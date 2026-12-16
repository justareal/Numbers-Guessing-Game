import random

ending = "Correct!"


def check_number(guess, randomnumber):
    if guess > randomnumber:
        return "Lower!"
    elif guess < randomnumber:
        return "Higher!"
    else:
        return ending


def main():
    randomnumber = random.randint(1, 100)
    print("Guess a random number")

    while True:
        try:
            guess = int(input())
        except ValueError:
            print("Please enter a number.")
            continue

        result = check_number(guess, randomnumber)
        print(result)
        if result == ending:
            break


if __name__ == "__main__":
    main()