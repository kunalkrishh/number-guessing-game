import random
secret_number = random.randint(1, 100)

print("Guess a number between 1 and 100!")
print("You have only 5 attempts!")

attempts = 0

while attempts < 5:

    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too Low! Try Again.")

    elif guess > secret_number:
        print("Too High! Try Again.")

    else:
        print("Congratulations! Correct Guess!")
        print("Attempts:", attempts)
        break

else:
    print("Game Over!")
    print("The correct number was:", secret_number)