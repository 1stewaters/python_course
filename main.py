import lesson_print
import lesson_variables
import lesson_datatypes
import lesson_conditionals   # NEW LESSON
import lesson_loops # NEW LESSON

def show_menu():
    print("\n==============================================")
    print("        PYTHON BEGINNER COURSE — MAIN MENU")
    print("==============================================")
    print("1. Lesson 1 — print() Function")
    print("2. Lesson 2 — Variables")
    print("3. Lesson 3 — Data Types")
    print("4. Lesson 4 — Conditionals")
    print("5. Lesson 5 - Loops")
    print("6. Exit")

    choice = input("Choose a lesson number: ")

    if choice == "1":
        lesson_print.run_lesson()
    elif choice == "2":
        lesson_variables.run_lesson()
    elif choice == "3":
        lesson_datatypes.run_lesson()
    elif choice == "4":
        lesson_conditionals.run_lesson()
    elif choice == "5":
        lesson_loops.run_lesson()
    elif choice == "6":
        print("Goodbye!")
        return False   # tells main loop to stop
    else:
        print("Invalid choice. Please try again.\n")

    return True


# MAIN LOOP
while True:
    if not show_menu():
        break
