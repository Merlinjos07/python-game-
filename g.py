import random

def play_game():
    print("\n🎯 Welcome to the Number Guessing Game!")

    # Difficulty selection
    print("\nChoose Difficulty Level:")
    print("1. Easy (1 to 50, 10 attempts)")
    print("2. Medium (1 to 100, 7 attempts)")
    print("3. Hard (1 to 200, 5 attempts)")

    choice = input("Enter your choice (1/2/3): ")

    if choice == '1':
        max_num = 50
        attempts = 10
    elif choice == '2':
        max_num = 100
        attempts = 7
    elif choice == '3':
        max_num = 200
        attempts = 5
    else:
        print("Invalid choice! Defaulting to Medium.")
        max_num = 100
        attempts = 7

    secret_number = random.randint(1, max_num)

    print(f"\nI have selected a number between 1 and {max_num}.")
    print(f"You have {attempts} attempts to guess it!")

    for i in range(attempts):
        try:
            guess = int(input(f"\nAttempt {i+1}: Enter your guess: "))

            if guess < secret_number:
                print("📉 Too low!")
            elif guess > secret_number:
                print("📈 Too high!")
            else:
                print(f"🎉 Correct! You guessed the number in {i+1} attempts.")
                return

        except ValueError:
            print("⚠️ Please enter a valid number!")

    print(f"\n❌ Game Over! The correct number was {secret_number}.")


def main():
    while True:
        play_game()

        again = input("\nDo you want to play again? (yes/no): ").lower()
        if again != 'yes':
            print("👋 Thanks for playing!")
            break


if __name__ == "__main__":
    main()
