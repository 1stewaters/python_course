# ============================================================
#  Python Course — Lesson: Loops
#  Author: Steve Waters
#  Description:
#      This lesson teaches students how to use loops in Python.
#      Topics include: for loops, while loops, break, continue,
#      and a small mini‑project at the end.
# ============================================================

import random

def run_lesson():
    print("=== Python Lesson: Loops ===\n")

    print("1. FOR LOOPS\n")
    print("A for loop repeats once for each item in a sequence.\n")

    # ------------------------------------------------------------
    # Lists vs range()
    # ------------------------------------------------------------
    print("Lists vs range():\n")
    print("• Square brackets [] create a LIST — you write the items yourself.")
    print("• Parentheses () call a FUNCTION — Python generates the items for you.\n")

    print("Example of a list:")
    print("[1, 2, 3, 4, 5]  → You created this sequence.\n")

    print("Example of range():")
    print("range(1, 6)     → Python creates 1, 2, 3, 4, 5 for you.\n")

    # ------------------------------------------------------------
    # Example 1: Looping through a list
    # ------------------------------------------------------------
    print("Example 1: Looping through a list")
    print("In this example, we create a LIST using square brackets [].")
    print("A list is a collection of items that you write out manually.\n")

    numbers = [1, 2, 3, 4, 5]
    print("numbers =", numbers)

    print("Looping through the list:")
    for n in numbers:
        print("Number:", n)

    print("\n")

    # ------------------------------------------------------------
    # Example 2: Using range()
    # ------------------------------------------------------------
    print("Example 2: Using range()")
    print("The range() function automatically generates a sequence of numbers.")
    print("You don't write the numbers yourself — Python creates them for you.\n")

    print("range(1, 6) means: start at 1, stop BEFORE 6.")
    print("So it produces: 1, 2, 3, 4, 5\n")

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
    print("4. MINI‑PROJECT: Simple Guessing Game\n")

    secret = random.randint(1, 10)

    print("Try to guess the secret number between 1 and 10.\n")

    guess = input("Enter your guess: ")

    if guess.isdigit() and int(guess) == secret:
        print("Correct! You guessed the number!\n")
    else:
        print(f"Not quite. The number was {secret}.\n")

    print("Game over.\n")

    print("\nLesson complete!")
