print("===Welcome to the number guesser===")
secret_number = 27
tries_left = 5

while tries_left > 0:
    try:
        guess = int(input("Enter your guess for the number: "))
    except ValueError:
        print("Invalid input! Please enter a whole number.")
        continue

    if guess == secret_number:
        print("You have guessed the correct answer!")
        break
    else:
        tries_left -= 1
        if tries_left > 1:
            print(f"Incorrect answer, you have {tries_left} more tries.")
        elif tries_left == 1:
            print("Incorrect answer, you have one more try.")
        else:
            print(f"You have failed to guess the answer. The answer was: {secret_number}")
