import random

def get_difficulty():
    print("\n🎮 Welcome to the Number Guessing Game!")
    print("=" * 40)
    print("Choose a difficulty level:")
    print("  1. Easy   — 1 to 50   (10 attempts)")
    print("  2. Medium — 1 to 100  (7 attempts)")
    print("  3. Hard   — 1 to 200  (5 attempts)")
    print("=" * 40)

    while True:
        choice = input("Enter 1, 2, or 3: ").strip()
        if choice == "1":
            return 50, 10, "Easy"
        elif choice == "2":
            return 100, 7, "Medium"
        elif choice == "3":
            return 200, 5, "Hard"
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")


def play_game():
    max_number, max_attempts, level = get_difficulty()
    secret = random.randint(1, max_number)
    attempts = 0

    print(f"\n🔢 [{level}] I've picked a number between 1 and {max_number}.")
    print(f"   You have {max_attempts} attempts. Good luck!\n")

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        print(f"  Attempts left: {remaining}")

        try:
            guess = int(input("  Your guess: "))
        except ValueError:
            print("  ⚠️  Please enter a valid whole number.\n")
            continue

        if guess < 1 or guess > max_number:
            print(f"  ⚠️  Please guess between 1 and {max_number}.\n")
            continue

        attempts += 1

        if guess == secret:
            print(f"\n🎉 Correct! You guessed it in {attempts} attempt(s)!")
            score = max(100 - (attempts - 1) * 10, 10)
            print(f"   ⭐ Score: {score} points")
            return True
        elif guess < secret:
            diff = secret - guess
            if diff <= 5:
                print("  🔥 Very warm! Go higher.\n")
            elif diff <= 15:
                print("  ☀️  Warm! Go higher.\n")
            else:
                print("  ❄️  Too low! Go much higher.\n")
        else:
            diff = guess - secret
            if diff <= 5:
                print("  🔥 Very warm! Go lower.\n")
            elif diff <= 15:
                print("  ☀️  Warm! Go lower.\n")
            else:
                print("  ❄️  Too high! Go much lower.\n")

    print(f"\n💀 Game over! You've used all {max_attempts} attempts.")
    print(f"   The secret number was: {secret}")
    return False


def main():
    wins = 0
    losses = 0

    while True:
        won = play_game()
        if won:
            wins += 1
        else:
            losses += 1

        print(f"\n📊 Stats — Wins: {wins} | Losses: {losses}")
        print("-" * 40)
        again = input("Play again? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\n👋 Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()