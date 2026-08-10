print("=== Introduction to Variables ===\n")

print("In the last lesson, you saw something called a VARIABLE.")
print("Now it's time to learn what a variable really is.\n")

# --- What is a variable? ---
print("What is a VARIABLE?")
print("A variable is a name that you create to store a value.")
print("You can think of a variable as a container that holds information.")
print("This information can be text, numbers, or other kinds of data.\n")

# --- Why variables matter ---
print("Why do we need variables?")
print("Without variables, Python would forget everything immediately.")
print("Variables allow your program to remember information and use it later.")
print("For example, you can store a person's name in a variable and print it whenever you need it.\n")

# --- How to create a variable ---
print("How do we CREATE a variable?")
print("You create a variable by choosing a name, typing an equals sign, and giving it a value.")
print("For example: name = 'Alice'")
print("This means the variable named 'name' now holds the text Alice.\n")

print("Important: The variable name goes on the LEFT, and the value goes on the RIGHT.")
print("Python reads this as: 'Bind this name to this value.'\n")

# --- Variable name vs value ---
print("Can a variable have the same name as its value?")
print("Yes. For example: name = 'name'")
print("The variable name is on the LEFT, and the text 'name' is just a VALUE on the RIGHT.")
print("Even if they look the same to us, Python treats them as completely different things.")
print("The variable is a label, and the text is data stored inside that label.\n")

# --- Why this is bad practice ---
print("Is it a good idea to name a variable the same as its value?")
print("No. Even though Python allows it, it is considered bad practice.")
print("For example: name = 'name' works, but it can confuse the person reading the code.")
print("Good variable names should describe what the value MEANS, not what the value LOOKS LIKE.")
print("Clear names make your code easier to read and understand.\n")

# --- How Python stores variables ---
print("How does Python STORE a variable and its value?")
print("When you create a variable, Python stores the VALUE in memory.")
print("The VARIABLE NAME is just a label that points to that value.")
print("Think of memory as a warehouse full of boxes, and the variable name is a label on one of the boxes.")
print("The label does not contain the value — it simply points to where the value is stored.\n")

# --- NEW TRANSITION YOU REQUESTED ---
print("Changing a variable is one of the most common things you will do in Python.")
print("Programs update information constantly, so variables often change as the program runs.\n")

# --- What happens when a variable changes ---
print("What happens when you change a variable?")
print("Python does not change the old value. Instead, the variable name is moved to point to a NEW value.")
print("The old value stays in memory until Python decides it is no longer needed.\n")

print("Next, we will look at examples of creating variables, printing them, and changing their values...\n")

print("=== Demonstration 1: Creating and printing a variable ===")

# Variables can hold different kinds of values, such as text or numbers.
# We will learn more about value types in a later lesson.

name = "Alice"
print("The variable 'name' contains:", name)

print()  # Blank line for spacing


print("=== Demonstration 2: Changing the value of a variable ===\n")

# Start by creating a variable with an initial value
name = "Alice"
print("The variable 'name' starts with the value:", name)

# Now change the value stored in the same variable
name = "Bob"
print("After changing it, the variable 'name' now contains:", name)

print("\nThis shows that a variable can be updated to hold new information as the program runs.\n")

print("=== Demonstration 3: Storing numbers in variables ===\n")

print("Variables can also store NUMBERS, not just text.")
print("When a variable holds a number, Python can do math with it.")
print("For example, Python can add, subtract, multiply, or divide numbers stored in variables.\n")

print("Important: Numbers do NOT use quotation marks.")
print("If you put a number in quotes, Python treats it as TEXT, not a real number.")
print("Without quotes, Python knows it is a numeric value and can perform math with it.\n")

# Create a variable that stores a number
age = 25
print("The variable 'age' contains the number:", age)

# Python can do math with numeric variables
age = age + 1
print("After adding 1, the variable 'age' now contains:", age)

# Another example with a different number
score = 10
print("\nThe variable 'score' starts at:", score)

score = score * 2
print("After multiplying by 2, 'score' now contains:", score)

print("\nThis shows how Python can perform math using numbers stored in variables.\n")

print("=== Demonstration 4: Using multiple variables together ===\n")

print("A program often needs more than one variable at the same time.")
print("Each variable stores its own piece of information, and Python can combine them when needed.")
print("This is useful for building sentences, doing math, keeping scores, or tracking different values.\n")

# --- Combining text variables ---
print("When variables store text, Python can combine them to build sentences.")
print("Each variable holds one piece of text, and Python joins them together when you print them.")
print("This is how programs create readable messages, names, labels, and other text output.\n")

# Create text variables
first_name = "Alice"
last_name = "Johnson"

print("First name:", first_name)
print("Last name:", last_name)

print("\nPython can combine these text variables to form a full sentence:")
print("My name is", first_name, last_name)

# --- Combining numeric variables ---
print("\nPython can also use multiple numeric variables together.")
print("When variables store numbers, Python can add, subtract, multiply, or divide them.")
print("This is useful for scores, totals, counters, and any kind of calculation.\n")

# Create numeric variables
a = 10
b = 5

print("a =", a)
print("b =", b)

total = a + b
print("a + b =", total)

print("\nThis shows how Python can use several variables at once to build text or perform math.\n")

