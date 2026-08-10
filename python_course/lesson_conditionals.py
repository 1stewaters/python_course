def run_lesson():
    print("\n==============================================")
    print("           LESSON 4 — CONDITIONALS")
    print("==============================================\n")

    print("Conditionals let your program make decisions.\n")
    print("They allow Python to run different code depending on whether")
    print("something is True or False.\n")

    print("The basic structure looks like this:\n")
    print("    if condition:")
    print("        do_something\n")

    print("You can also add:")
    print("    elif condition:")
    print("    else:\n")

    print("==============================================")
    print("                 IF STATEMENTS")
    print("==============================================\n")

    print("An if statement runs only when its condition is True.\n")
    print("Example:\n")
    print("    age = 18")
    print("    if age >= 18:")
    print("        print(\"You are an adult.\")\n")

    print("Output:")
    print("    You are an adult.\n")

    print("==============================================")
    print("               IF / ELSE STATEMENTS")
    print("==============================================\n")

    print("Use else when you want something to happen if the condition is False.\n")
    print("Example:\n")
    print("    score = 75")
    print("    if score >= 70:")
    print("        print(\"You passed!\")")
    print("    else:")
    print("        print(\"You did not pass.\")\n")

    print("==============================================")
    print("               IF / ELIF / ELSE")
    print("==============================================\n")

    print("Use elif when you have more than two possible outcomes.\n")
    print("Example:\n")
    print("    grade = 85")
    print("    if grade >= 90:")
    print("        print(\"A\")")
    print("    elif grade >= 80:")
    print("        print(\"B\")")
    print("    elif grade >= 70:")
    print("        print(\"C\")")
    print("    else:")
    print("        print(\"D or F\")\n")

    print("==============================================")
    print("     HOW PYTHON DECIDES WHICH ELIF TO RUN")
    print("==============================================\n")

    print("Python checks each condition from TOP to BOTTOM.\n")
    print("The FIRST condition that is True is the one that runs.\n")
    print("Python does not jump around or search for the 'right' elif.\n")
    print("It simply evaluates each condition in order.\n")

    print("Example:\n")
    print("    choice = \"c\"\n")
    print("    if choice == \"a\":")
    print("        print(\"A selected\")")
    print("    elif choice == \"b\":")
    print("        print(\"B selected\")")
    print("    elif choice == \"c\":")
    print("        print(\"C selected\")\n")

    print("Python checks:")
    print("    - Is choice 'a'? No.")
    print("    - Is choice 'b'? No.")
    print("    - Is choice 'c'? Yes → run that block.\n")

    print("Only the FIRST True condition runs.\n")

    print("==============================================")
    print("   WHERE CONDITIONAL VALUES COME FROM (NOT JUST input)")
    print("==============================================\n")

    print("Conditions can be based on ANY value in your program.\n")
    print("The value might come from:\n")
    print("    - user input")
    print("    - a sensor reading")
    print("    - a file you read")
    print("    - a loop counter")
    print("    - a timer or clock")
    print("    - a random number")
    print("    - a function return value")
    print("    - a GUI event (like a button click)\n")

    print("Python does not care WHERE the value came from.")
    print("It only cares WHAT the value IS right now.\n")

    print("Example (no input involved):\n")
    print("    hour = 14")
    print("    if hour < 12:")
    print("        print(\"Morning\")")
    print("    elif hour < 18:")
    print("        print(\"Afternoon\")")
    print("    else:")
    print("        print(\"Evening\")\n")

    print("Example (sensor value):\n")
    print("    temperature = 92")
    print("    if temperature > 100:")
    print("        print(\"Overheating!\")")
    print("    elif temperature > 80:")
    print("        print(\"Warm\")")
    print("    else:")
    print("        print(\"Normal\")\n")

    print("Example (loop counter):\n")
    print("    for x in range(10):")
    print("        if x == 0:")
    print("            print(\"Start\")")
    print("        elif x == 5:")
    print("            print(\"Halfway\")")
    print("        elif x == 9:")
    print("            print(\"End\")\n")

    print("In all cases, the VALUE triggers the correct branch — not the event.\n")

    print("==============================================")
    print("        WHEN SHOULD YOU USE ELSE?")
    print("==============================================\n")

    print("Use else when you want to handle ALL remaining cases.\n")
    print("Use else when:")
    print("    - You want a default action.")
    print("    - You want to catch unexpected input.")
    print("    - You want to make sure something ALWAYS happens.\n")

    print("Example (good use of else):\n")
    print("    answer = \"maybe\"")
    print("    if answer == \"yes\":")
    print("        print(\"You said yes.\")")
    print("    elif answer == \"no\":")
    print("        print(\"You said no.\")")
    print("    else:")
    print("        print(\"Invalid input.\")\n")

    print("When NOT to use else:")
    print("    - When you only care about specific conditions.")
    print("    - When it's okay if nothing happens.")
    print("    - When you want to avoid catching errors silently.\n")

    print("Example (no else needed):\n")
    print("    mode = \"easy\"")
    print("    if mode == \"easy\":")
    print("        print(\"Starting easy mode...\")")
    print("    elif mode == \"hard\":")
    print("        print(\"Starting hard mode...\")\n")

    print("==============================================")
    print("               COMPARISON OPERATORS")
    print("==============================================\n")

    print("These operators compare values and return True or False:\n")
    print("    ==   equal to")
    print("    !=   not equal to")
    print("    >    greater than")
    print("    <    less than")
    print("    >=   greater or equal")
    print("    <=   less or equal\n")

    print("==============================================")
    print("               LOGICAL OPERATORS")
    print("==============================================\n")

    print("Logical operators combine conditions:\n")
    print("    and   → both must be True")
    print("    or    → at least one must be True")
    print("    not   → reverses True/False\n")

    print("==============================================")
    print("                   EXERCISES")
    print("==============================================\n")

    print("Try these in your own Python file.\n")

    print("1) Ask the user for their age. If they are 18 or older, print")
    print("   \"Adult\". Otherwise print \"Minor\".\n")

    print("2) Ask the user for a test score. Print A, B, C, D, or F.\n")

    print("3) Ask the user for a number. Print whether it is positive,")
    print("   negative, or zero.\n")

    print("4) Ask the user for two numbers. Print which one is larger.\n")

    print("5) Ask the user if they completed their homework (yes/no).")
    print("   Convert the answer to a boolean and print a message.\n")

    print("==============================================")
    print("         END OF LESSON — CONDITIONALS")
    print("==============================================\n")

    input("Press Enter to return to the main menu...")
