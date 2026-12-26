# import random

# secret = random.randint(1,100)

# attempts = 0
# guess = None

# print("guess the number betwen 1 to 100:- ")

# while guess != secret:
#     guess = int(input("enter your guessed number:- "))
#     attempts += 1
    
#     if guess < secret:
#         print("hint!- too low")

#     elif guess > secret:
#         print("hint!- too high")

# print("correct ! you guessed")
# print(f"you guessed in {attempts} attempts")

# import random

# score = 0

# guess = input("enter your head or tail (h / t)").lower()

# while guess == random.choice(["h","t"]):
#     score += 1
#     print(f"correct {score}")
#     guess = input("head or tail? (h/t)")

# print(f"wrong ! game over , final score {score}")



import random

print("=" * 40)
print("       WELCOME TO GUESSMASTER")
print("=" * 40)

name = input("Enter your name: ")

wins = 0
losses = 0

while True:

    print(f"\nWelcome, {name}!")

    print("\nSelect Difficulty:")
    print("1. Easy   (1-50)")
    print("2. Medium (1-100)")
    print("3. Hard   (1-200)")

    choice = input("Enter your choice: ")

    if choice == "1":
        limit = 50
        max_attempts = 10

    elif choice == "2":
        limit = 100
        max_attempts = 7

    elif choice == "3":
        limit = 200
        max_attempts = 5

    else:
        print("Invalid choice!")
        continue

    secret = random.randint(1, limit)

    attempts = 0
    score = 0
    won = False

    print(f"\nGuess the number between 1 and {limit}")
    print(f"You have {max_attempts} attempts.")

    while attempts < max_attempts:

        guess = input("\nEnter your guessed number: ")

        if not guess.isdigit():
            print("Please enter a valid number!")
            continue

        guess = int(guess)

        if guess < 1 or guess > limit:
            print("Number is out of range!")
            continue

        attempts += 1

        if guess == secret:
            won = True
            score = (max_attempts - attempts + 1) * 100

            print("\nCongratulations! You won!")
            break

        elif guess < secret:
            print("Hint: Too low!")

        else:
            print("Hint: Too high!")

        if abs(secret - guess) <= 5:
            print("You are very close!")

        print(f"Attempts left: {max_attempts - attempts}")

    if won == True:
        wins += 1

    else:
        losses += 1
        print("\nGame Over!")

    print("\n" + "=" * 40)
    print("             GAME RESULT")
    print("=" * 40)

    print(f"Player: {name}")
    print(f"Secret Number: {secret}")
    print(f"Attempts Used: {attempts}")
    print(f"Score: {score}")
    print(f"Total Wins: {wins}")
    print(f"Total Losses: {losses}")

    again = input("\nPlay again? (yes/no): ").lower()

    if again != "yes":
        print(f"Thank you for playing, {name}!")
        break

