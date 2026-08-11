# ============================================================
#  Python Course — Lesson: Loops
#  Author: Steve Waters
#  Description:
#      This lesson teaches students how to use loops in Python.
#      Topics include: for loops, while loops, break, continue,
#      loop control summary, and two mini‑projects.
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

    print("Example: break stops the loop early:")
    for i in range(1, 10):
        if i == 5:
            print("Reached 5, breaking out of loop.")
            break
        print("i =", i)

    print("\n")

    print("Example: continue skips an iteration:")
    for i in range(1, 10):
        if i % 2 == 0:
            continue
        print("Odd number:", i)

    print("\n")

    # ------------------------------------------------------------
    # LOOP CONTROL SUMMARY — What, When, Where, Why
    # ------------------------------------------------------------
    print("LOOP CONTROL SUMMARY\n")

    print("Loop control statements let you change how a loop behaves.")
    print("They make loops flexible, efficient, and responsive.\n")

    print("WHAT:")
    print("• break    → stops the loop immediately")
    print("• continue → skips the current iteration\n")

    print("WHEN:")
    print("• Use break when you found what you need and want to stop early")
    print("• Use continue when you want to ignore certain items but keep looping\n")

    print("WHERE:")
    print("• Loop control always appears INSIDE a loop")
    print("• It is always triggered by a condition (an if‑statement)\n")

    print("WHY:")
    print("• Makes loops smarter and more efficient")
    print("• Avoids unnecessary work")
    print("• Helps filter data, validate input, and control flow\n")

    print("Example uses:")
    print("• Stop searching when a match is found (break)")
    print("• Skip invalid or unwanted data (continue)")
    print("• Exit infinite loops safely (break)\n")

    # ------------------------------------------------------------
    # MINI‑PROJECT: Find the First Even Number
    # ------------------------------------------------------------
    print("MINI‑PROJECT: Find the First Even Number\n")

    numbers = [3, 7, 9, 11, 14, 21, 33]
    print("Numbers:", numbers)
    print("Searching for the first even number...\n")

    for num in numbers:
        if num % 2 != 0:
            print(f"{num} is odd — skipping it.")
            continue
        print(f"{num} is even — stopping the search.")
        break

    print("\nMini‑project complete!\n")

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
