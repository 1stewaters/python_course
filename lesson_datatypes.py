def run_lesson():
    print("\n==============================================")
    print("          LESSON 3 — PYTHON DATA TYPES")
    print("==============================================\n")

    # -------------------------------
    # SECTION 1 — What is a Data Type?
    # -------------------------------
    print("A data type describes the kind of value stored in a variable.")
    print("Python needs to know the type so it can store the value correctly,")
    print("compare it, and perform operations with it.\n")

    print("The four most common beginner data types are:")
    print("    1. String  (text)")
    print("    2. Integer (whole numbers)")
    print("    3. Float   (decimal numbers)")
    print("    4. Boolean (True/False)\n")

    # -------------------------------
    # SECTION 2 — Strings
    # -------------------------------
    print("==============================================")
    print("                 STRINGS")
    print("==============================================\n")

    print("A string is text inside quotes.")
    print("Examples:")
    print('    name = "Steve"')
    print('    greeting = "Hello, world!"\n\n')

    print("Strings can contain letters, numbers, and symbols — as long as")
    print("they are inside quotes.\n")

    # -------------------------------
    # SECTION 3 — Integers
    # -------------------------------
    print("==============================================")
    print("                 INTEGERS")
    print("==============================================\n")

    print("Integers are whole numbers with no decimal point.")
    print("Examples:")
    print("    age = 32")
    print("    score = 100")
    print("    temperature = -5\n")

    print("Integers are used for counting, indexing, and math operations.\n")

    # -------------------------------
    # SECTION 4 — Floats
    # -------------------------------
    print("==============================================")
    print("                  FLOATS")
    print("==============================================\n")

    print("Floats are numbers with a decimal point.")
    print("Examples:")
    print("    price = 19.99")
    print("    height = 5.8")
    print("    distance = 3.14\n")

    print("Floats are used for measurements, money, and precise values.\n")

    # -------------------------------
    # SECTION 5 — Booleans
    # -------------------------------
    print("==============================================")
    print("                 BOOLEANS")
    print("==============================================\n")

    print("Booleans represent True or False values.")
    print("Examples:")
    print("    is_student = True")
    print("    is_tired = False\n")

    print("Booleans are used in logic, conditions, and decision-making.\n")

    # -------------------------------
    # SECTION 6 — Using type()
    # -------------------------------
    print("==============================================")
    print("                 THE type() FUNCTION")
    print("==============================================\n")

    print("The type() function tells you the data type of a value.")
    print("Python uses types like string, integer, float, and boolean.")
    print("When you call type(), Python shows the type using its class name,")
    print("such as <class 'str'> or <class 'int'>.\n")

    print("Examples:")
    print('    print(type("Hello"))')
    print("    print(type(42))")
    print("    print(type(3.14))")
    print("    print(type(True))\n")

    print("Output:")
    print("    <class 'str'>")
    print("    <class 'int'>")
    print("    <class 'float'>")
    print("    <class 'bool'>\n")

    # -------------------------------
    # SECTION 7 — Type Conversion
    # -------------------------------
    print("==============================================")
    print("               TYPE CONVERSION")
    print("==============================================\n")

    print("You can convert values between types using:")
    print("    int()   → convert to integer")
    print("    float() → convert to float")
    print("    str()   → convert to string\n")

    print("Examples:")
    print("    age = int('30')")
    print("    price = float('19.99')")
    print("    text = str(123)\n")
    # -------------------------------
    # SECTION 8 — Why Type Conversion Matters
    # -------------------------------
    print("==============================================")
    print("           WHY TYPE CONVERSION MATTERS")
    print("==============================================\n")

    print("Type conversion is important because Python does not always give you")
    print("data in the format you need. Sometimes you must convert a value to")
    print("a different type before you can use it.\n")

    print("Here are some real examples:\n")

    print("1) User input is ALWAYS a string, even if the user types a number.")
    print('       age = input("Enter your age: ")')
    print("   If the user types 32, Python stores it as '32' (a string).")
    print("   You must convert it to an integer to do math:")
    print("       age = int(age)\n")

    print("2) Numbers from files or the internet often arrive as strings.")
    print('       price = "19.99"')
    print("   To calculate tax, you must convert it:")
    print("       price = float(price)\n")

    print("3) Combining text and numbers requires conversion.")
    print("       score = 100")
    print('       print("Your score is " + str(score))')
    print("   You cannot add a string and an integer without converting.\n")

    print("4) Converting floats to integers removes decimals.")
    print("       value = 9.99")
    print("       print(int(value))   # prints 9")
    print("   Useful for whole-number calculations.\n")

    print("5) Booleans help check if values are empty or not.")
    print('       name = ""')
    print("       print(bool(name))   # False")
    print('       name = "Steve"')
    print("       print(bool(name))   # True\n")

    print("Type conversion lets you control how Python treats your data so you")
    print("can perform the operations you need.\n")

    # -------------------------------
    # SECTION 9 — Exercises
    # -------------------------------
    print("==============================================")
    print("                   EXERCISES")
    print("==============================================\n")

    print("Try these in your own Python file.\n")

    print("1) Create one variable of each type:")
    print('       name = "Steve"')
    print("       age = 32")
    print("       height = 5.9")
    print("       is_hungry = True\n")

    print("2) Use type() to check each variable's type.\n")

    print("3) Convert a string number into an integer:")
    print('       num = "42"')
    print("       num = int(num)\n")

    print("4) Predict the output:")
    print("       x = 5")
    print("       y = 2.0")
    print("       print(type(x + y))\n")

    print("5) Convert a float to an integer and observe what happens:")
    print("       value = 9.99")
    print("       print(int(value))\n")

    # -------------------------------
    # END OF LESSON
    # -------------------------------
    print("==============================================")
    print("        END OF LESSON — PYTHON DATA TYPES")
    print("==============================================\n")

    input("Press Enter to return to the main menu...")
