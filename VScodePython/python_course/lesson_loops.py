# ============================================================
#  Python Course — Lesson: Loops
#  Author: Steve Waters
#  Description:
#      This lesson teaches students how to use loops in Python.
#      Topics include: for loops, while loops, break, continue,
#      and a small mini‑project at the end.
# ============================================================

def run_lesson():
    print("=== Python Lesson: Loops ===\n")

    # ------------------------------------------------------------
    # 1. FOR LOOPS
    # ------------------------------------------------------------
    print("1. FOR LOOPS\n")

    print("A for loop repeats once for each item in a sequence.\n")

    # Example 1: Looping through a list
    numbers = [1, 2, 3, 4, 5]
    print("Example: Looping through a list:")
    for n in numbers:
        print("Number:", n)

    print("\n")

    # Example 2: Using range()
    print("Example: Using range() to count:")
    for i in range(1, 6):
        print("Count:", i)

    print("\n")


    # ------------------------------------------------------------
    # 2. WHILE LOOPS
    # ------------------------------------------------------------
    print("2. WHILE LOOPS\n")

    print("A while loop repeats as long as a condition is true.\n")

    # Example: Counting with a while loop
    count = 0
    print("Example: Counting with a while loop:")
    while count < 5:
        print("Count:", count)
        count += 1

    print("\n")


    # ------------------------------------------------------------
    # 3. LOOP CONTROL: break and continue
    # ------------------------------------------------------------
    print("3. LOOP CONTROL\n")

    # break example
    print("Example: break stops the loop early:")
    for i in range(1, 10):
        if i == 5:
            print("Reached 5, breaking out of loop.")
            break
        print("i =", i)

    print("\n")

    # continue example
    print("Example: continue skips an iteration:")
    for i in range(1, 10):
        if i % 2 == 0:
            continue  # skip even numbers
        print("Odd number:", i)

    print("\n")


    # ------------------------------------------------------------
    # 4. MINI‑PROJECT: Number Guessing Game
    # ------------------------------------------------------------
    print("4. MINI‑PROJECT: Number Guessing Game\n")

    print("Try to guess the secret number between 1 and 10.\n")

    secret = 7
    attempts = 0

    while True:
        guess = input("Enter your guess (or 'quit' to stop): ")

        if guess.lower() == "quit":
            print("You chose to quit. Goodbye!")
            break

        if not guess.isdigit():
            print("Please enter a number.")
            continue

        guess = int(guess)
        attempts += 1

        if guess == secret:
            print("Correct! You guessed the number in", attempts, "attempts.")
            break
        elif guess < secret:
            print("Too low, try again.")
        else:
            print("Too high, try again.")

    print("\nLesson complete!")
