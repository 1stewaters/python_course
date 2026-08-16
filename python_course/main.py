from settings import (
    header, subheader, prompt, success, error, example
)

import lesson_print
import lesson_variables
import lesson_datatypes
import lesson_conditionals
import lesson_loops

def show_menu():
    print("\n==============================================")
    print("        PYTHON BEGINNER COURSE — MAIN MENU")
    print("==============================================")
    print("1. Lesson 1 — print() Function")
    print("2. Lesson 2 — Variables")
    print("3. Lesson 3 — Data Types")
    print("4. Lesson 4 — Conditionals")
    print("5. Lesson 5 — Loops")
    print("6. Exit")
    return input("Enter your choice: ")

# MAIN LOOP
while True:
    choice = show_menu()

    if choice == "1":
        lesson_print.run_lesson()
        input("\nPress Enter to return to the main menu...")

    elif choice == "2":
        lesson_variables.run_lesson()
        input("\nPress Enter to return to the main menu...")

    elif choice == "3":
        lesson_datatypes.run_lesson()
        input("\nPress Enter to return to the main menu...")

    elif choice == "4":
        lesson_conditionals.run_lesson()
        input("\nPress Enter to return to the main menu...")

    elif choice == "5":
        lesson_loops.run_lesson()
        input("\nPress Enter to return to the main menu...")

    elif choice == "6":
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
