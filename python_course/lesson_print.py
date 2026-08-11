def run_lesson():
    print("\n==============================================")
    print("        LESSON 1 — INTRODUCTION TO print()")
    print("==============================================\n")

    # -------------------------------
    # SECTION 1 — What print() Does
    # -------------------------------
    print("The print() function is the very first tool you learn in Python.")
    print("Its job is simple: it shows text or values on the screen so you")
    print("can see what your program is doing.\n")

    print("You write it like this:\n")
    print('    print("Hello, world!")\n')

    print("Anything inside the parentheses will be shown on the screen.")
    print("If it's text, it must be inside quotation marks.\n")

    # -------------------------------
    # SECTION 2 — Basic Examples
    # -------------------------------
    print("==============================================")
    print("                BASIC EXAMPLES")
    print("==============================================\n")

    print("Example 1:")
    print('    print("Python is fun!")')
    print("\nOutput:")
    print("    Python is fun!\n")

    print("Example 2:")
    print('    print(5 + 3)')
    print("\nOutput:")
    print("    8\n")

    print("Example 3:")
    print('    print("The answer is:", 42)')
    print("\nOutput:")
    print("    The answer is: 42\n")

    # -------------------------------
    # SECTION 3 — Quotes and Text
    # -------------------------------
    print("==============================================")
    print("           USING QUOTES IN print()")
    print("==============================================\n")

    print("Python needs quotation marks to understand text.")
    print("You can use either single or double quotes:\n")

    print('    print("Hello")')
    print("    print('Hello')\n")

    print("Both lines above do the same thing.\n")

    print("If you need quotes *inside* your text, you can do this:\n")
    print('    print("He said, \'Hello\'")')
    print('    print(\'She said, "Hi there!"\')\n')

    # -------------------------------
    # SECTION 4 — Escape Characters
    # -------------------------------
    print("==============================================")
    print("           ESCAPE CHARACTERS (\\n, \\t)")
    print("==============================================\n")

    print("Escape characters let you format text inside print().")
    print("The two most common are:\n")
    print("    \\n  → new line")
    print("    \\t  → tab (indent)\n")

    print("Example:")
    print('    print("Line 1\\nLine 2")')
    print("\nOutput:")
    print("    Line 1")
    print("    Line 2\n")

        # -------------------------------
    # SECTION 5 — Interactive Exercises
    # -------------------------------
    print("==============================================")
    print("                   EXERCISES")
    print("==============================================\n")

    print("You may choose how many exercises you want to do.")
    print("Type 'quit' at any time to stop.\n")

    import random

    # ------------------------------------------------------------
    # EXERCISE BANK — Each exercise is a function returning text
    # ------------------------------------------------------------

    def ex_basic_print():
        print("EXERCISE: Write a print() statement that shows your name.")
        print('Example: print("My name is Steve")\n')
        return "basic"

    def ex_food_print():
        print("EXERCISE: Write a print() statement that shows your favorite food.")
        print('Example: print("My favorite food is tacos")\n')
        return "basic"

    def ex_math_print():
        print("EXERCISE: Write a print() statement that prints a math result.")
        print("Example: print(12 * 4)\n")
        return "math"

    def ex_newline_print():
        print("EXERCISE: Use \\n to print two lines in one statement.")
        print('Example: print("First line\\nSecond line")\n')
        return "formatting"

    def ex_tab_print():
        print("EXERCISE: Use \\t to indent part of your text.")
        print('Example: print("Item:\\tApple")\n')
        return "formatting"

    def ex_quotes_inside():
        print("EXERCISE: Print a sentence containing quotes inside quotes.")
        print('Example: print("He said, \'Hello\'")\n')
        return "quotes"

    def ex_double_quotes_inside():
        print("EXERCISE: Print a sentence containing double quotes inside single quotes.")
        print("Example: print('She said, \"Hi there!\"')\n")
        return "quotes"

    # ------------------------------------------------------------
    # ORGANIZE EXERCISES BY CATEGORY
    # ------------------------------------------------------------
    exercises_by_category = {
        "basic": [ex_basic_print, ex_food_print],
        "math": [ex_math_print],
        "formatting": [ex_newline_print, ex_tab_print],
        "quotes": [ex_quotes_inside, ex_double_quotes_inside]
    }

    # ------------------------------------------------------------
    # MODE SELECTION
    # ------------------------------------------------------------
    print("Choose your exercise mode:\n")
    print("1) Quick Practice (3 exercises)")
    print("2) Full Practice (one from each category)")
    print("3) Challenge Mode (all exercises randomized)")
    print("4) Skip exercises\n")

    mode = input("Enter your choice: ").strip().lower()

    if mode == "4" or mode == "skip":
        print("\nExercises skipped.\n")
        return

    # ------------------------------------------------------------
    # BUILD EXERCISE LIST BASED ON MODE
    # ------------------------------------------------------------
    selected_exercises = []

    if mode == "1":
        # Quick mode: pick 3 random exercises from any category
        all_ex = []
        for cat in exercises_by_category.values():
            all_ex.extend(cat)
        selected_exercises = random.sample(all_ex, 3)

    elif mode == "2":
        # Full mode: pick one exercise from each category
        for cat in exercises_by_category.values():
            selected_exercises.append(random.choice(cat))

    elif mode == "3":
        # Challenge mode: all exercises, randomized order
        all_ex = []
        for cat in exercises_by_category.values():
            all_ex.extend(cat)
        random.shuffle(all_ex)
        selected_exercises = all_ex

    else:
        print("\nInvalid choice. Returning to lesson.\n")
        return

    # ------------------------------------------------------------
    # EXERCISE RUNNER
    # ------------------------------------------------------------
    for exercise in selected_exercises:
        category = exercise()

        while True:
            student_code = input("Enter your print() code (or 'skip'/'quit'): ").strip()

            if student_code.lower() == "quit":
                print("\nExiting exercises...\n")
                return

            if student_code.lower() == "skip":
                print("\nSkipping to next exercise...\n")
                break

            print("\nChecking your code...\n")

            try:
                output_capture = []

                def fake_print(*args, **kwargs):
                    output_capture.append(" ".join(str(a) for a in args))

                sandbox = {"print": fake_print}

                exec(student_code, sandbox)

                if len(output_capture) == 0:
                    print("✘ Nothing was printed.")
                    print("Make sure you used print() correctly.\n")
                else:
                    print("✔ Your code printed:", output_capture[0])
                    print("Great job!\n")
                    break  # move to next exercise

            except Exception as e:
                print("✘ Error in your code:")
                print(e)
                print("\nTry again or type 'skip' or 'quit'.\n")

    print("           END OF LESSON — print()")
    print("==============================================\n")

    input("Press Enter to return to the main menu...")
