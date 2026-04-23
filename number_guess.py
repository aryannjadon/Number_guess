import random

def play_game():
    print("="*40)
    print("🎯 WELCOME TO THE NUMBER GUESSING GAME")
    print("="*40)

    # Difficulty level
    print("Select Difficulty Level:")
    print("1. Easy (1–50)")
    print("2. Medium (1–100)")
    print("3. Hard (1–200)")

    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        limit = 50
    elif choice == "2":
        limit = 100
    elif choice == "3":
        limit = 200
    else:
        print("Invalid choice! Defaulting to Medium.")
        limit = 100

    num = random.randint(1, limit)
    print(f"\nI have selected a number between 1 and {limit}.")
    print("Try to guess it!\n")

    tries = 0

    while True:
        try:
            guess = int(input("🔢 Enter your guess: "))
            tries += 1

            if guess < 1 or guess > limit:
                print(f"⚠️ Please enter a number between 1 and {limit}\n")
                continue

            if guess == num:
                print("\n🎉 Congratulations!")
                print(f"✅ You guessed the number {num} in {tries} tries!")
                print("="*40)
                break

            elif guess > num:
                print("📈 Too high! Try a smaller number.\n")

            else:
                print("📉 Too low! Try a bigger number.\n")

        except ValueError:
            print("❌ Invalid input! Please enter a number.\n")


# Replay feature
while True:
    play_game()
    again = input("\n🔁 Do you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("👋 Thanks for playing! See you next time.")
        break