# Import Python's built-in Tkinter library.
# The shorter name "tk" is the usual convention used by Python programmers.
import tkinter as tk

# Import ttk from Tkinter.
# ttk provides updated versions of widgets such as frames, labels, and buttons.
from tkinter import ttk

# Import messagebox from Tkinter.
# It allows the program to display error messages in a small pop-up window.
from tkinter import messagebox


# Define a class for the entire Python course application.
# A class helps keep the application's information and functions organized.
class PythonCourseApp:
    """Main Tkinter application for the Python beginner course."""

    # The __init__ method runs automatically when an object is created
    # from the PythonCourseApp class.
    def __init__(self, root):
        # Store the main Tkinter window in an instance variable.
        # Using self.root lets other methods in this class access the window.
        self.root = root

        # Set the text displayed in the window's title bar.
        self.root.title("Python Beginner Course")

        # Set the window's starting size.
        # The first number is the width, and the second is the height.
        self.root.geometry("900x650")

        # Set the smallest size to which the user can resize the window.
        self.root.minsize(700, 500)

        # Call the method that creates the application's visual styles.
        self.configure_styles()

        # Create a frame that will hold the current screen.
        # The menu and lessons will all appear inside this frame.
        self.content_frame = ttk.Frame(
            self.root,
            padding=20,
        )

        # Place the content frame inside the main window.
        #
        # fill="both" lets the frame fill the available width and height.
        # expand=True lets the frame grow when the window is enlarged.
        self.content_frame.pack(
            fill="both",
            expand=True,
        )

        # Display the main menu when the application first starts.
        self.show_menu()

    # Define a method that controls the appearance of labels and buttons.
    def configure_styles(self):
        """Configure reusable styles for the application."""

        # Create a ttk Style object.
        # This object is used to configure the appearance of ttk widgets.
        style = ttk.Style()

        # Try to use the "clam" theme.
        # This theme usually provides a clean appearance on Windows.
        try:
            style.theme_use("clam")

        # A TclError can occur if the theme is unavailable.
        # The pass statement tells Python to continue using the default theme.
        except tk.TclError:
            pass

        # Create a style for the large title displayed at the top.
        style.configure(
            "Title.TLabel",
            font=("Segoe UI", 24, "bold"),
            anchor="center",
        )

        # Create a style for the smaller subtitle.
        style.configure(
            "Subtitle.TLabel",
            font=("Segoe UI", 12),
            anchor="center",
        )

        # Create a style for buttons displayed on the main menu.
        style.configure(
            "Menu.TButton",
            font=("Segoe UI", 13),
            padding=(15, 12),
        )

        # Create a style for navigation buttons used inside lessons.
        style.configure(
            "Navigation.TButton",
            font=("Segoe UI", 11),
            padding=(12, 8),
        )

    # Define a method that removes everything from the current screen.
    def clear_screen(self):
        """Remove all widgets currently displayed in the content frame."""

        # winfo_children() returns a list of widgets inside the frame.
        for widget in self.content_frame.winfo_children():

            # Destroy each widget so that another screen can be displayed.
            widget.destroy()

    # Define a method for opening Lesson 1.
    # This method runs only when the Lesson 1 button is clicked.
    def open_lesson_one(self):
        """Import and display Lesson 1 after the user selects it."""

        # Use try because the lesson file might not exist yet.
        try:
            # Import Lesson 1 only after its button has been clicked.
            # Importing it here allows the main menu to open without it.
            import lesson_print_tkinter

            # Call the show_lesson function inside the Lesson 1 file.
            lesson_print_tkinter.show_lesson(
                # Tell the lesson where to display its widgets.
                self.content_frame,

                # Give the lesson a way to return to the main menu.
                self.show_menu,
            )

        # Catch an error caused by a missing Python module.
        except ModuleNotFoundError as error:
            # Check whether the missing module is the Lesson 1 file.
            if error.name == "lesson_print_tkinter":

                # Display a helpful graphical error message.
                messagebox.showerror(
                    "Lesson 1 Not Found",
                    "The file lesson_print_tkinter.py was not found.\n\n"
                    "Create and save it in the same folder as "
                    "main_tkinter.py.",
                )

            # If Lesson 1 exists but one of its own imports is missing,
            # raise the original error so it can be properly investigated.
            else:
                raise

    # Define a method for opening Lesson 2.
    # This method runs only when the Lesson 2 button is clicked.
    def open_lesson_two(self):
        """Import and display Lesson 2 after the user selects it."""

        # Use try because the lesson file might not exist yet.
        try:
            # Import Lesson 2 only after its button has been clicked.
            import lesson_variables_tkinter

            # Call the show_lesson function inside the Lesson 2 file.
            lesson_variables_tkinter.show_lesson(
                # Tell the lesson where to display its widgets.
                self.content_frame,

                # Give the lesson a way to return to the main menu.
                self.show_menu,
            )

        # Catch an error caused by a missing Python module.
        except ModuleNotFoundError as error:
            # Check whether the missing module is the Lesson 2 file.
            if error.name == "lesson_variables_tkinter":

                # Display a helpful graphical error message.
                messagebox.showerror(
                    "Lesson 2 Not Found",
                    "The file lesson_variables_tkinter.py was not found.\n\n"
                    "Create and save it in the same folder as "
                    "main_tkinter.py.",
                )

            # If Lesson 2 exists but one of its own imports is missing,
            # raise the original error for further investigation.
            else:
                raise

    # Define a method that creates and displays the main menu.
    def show_menu(self):
        """Display the main course menu."""

        # Remove any widgets left over from another screen.
        self.clear_screen()

        # Create the large title shown at the top of the menu.
        title_label = ttk.Label(
            # Place the label inside the main content frame.
            self.content_frame,

            # Set the words displayed by the label.
            text="PYTHON BEGINNER COURSE",

            # Apply the title style created earlier.
            style="Title.TLabel",
        )

        # Place the title label in the window.
        #
        # pady adds vertical space.
        # The first number adds space above the label.
        # The second number adds space below it.
        title_label.pack(
            pady=(40, 10),
        )

        # Create the instruction displayed below the main title.
        subtitle_label = ttk.Label(
            self.content_frame,
            text="Choose a lesson",
            style="Subtitle.TLabel",
        )

        # Place the subtitle below the title.
        subtitle_label.pack(
            pady=(0, 30),
        )

        # Create a separate frame for the menu buttons.
        # Grouping the buttons in a frame makes them easier to arrange.
        button_frame = ttk.Frame(
            self.content_frame,
        )

        # Place the button frame inside the content frame.
        #
        # fill="x" allows the frame to use the available horizontal space.
        # padx adds space on both the left and right sides.
        button_frame.pack(
            fill="x",
            padx=80,
        )

        # Create the button for Lesson 1.
        lesson_one_button = ttk.Button(
            # Place the button inside the button frame.
            button_frame,

            # Set the words displayed on the button.
            text="Lesson 1 — print() Function",

            # Apply the menu-button style created earlier.
            style="Menu.TButton",

            # Tell Tkinter which method to call when the button is clicked.
            #
            # Notice that there are no parentheses after open_lesson_one.
            # Tkinter needs the function itself, not its returned result.
            command=self.open_lesson_one,
        )

        # Place the Lesson 1 button in the button frame.
        #
        # fill="x" makes the button fill the frame horizontally.
        # pady=8 adds vertical space around the button.
        lesson_one_button.pack(
            fill="x",
            pady=8,
        )

        # Create the button for Lesson 2.
        lesson_two_button = ttk.Button(
            button_frame,
            text="Lesson 2 — Variables",
            style="Menu.TButton",

            # Call open_lesson_two when the button is clicked.
            command=self.open_lesson_two,
        )

        # Place the Lesson 2 button below the Lesson 1 button.
        lesson_two_button.pack(
            fill="x",
            pady=8,
        )

        # Create a button that closes the application.
        exit_button = ttk.Button(
            button_frame,
            text="Exit",
            style="Menu.TButton",

            # The destroy method closes the main Tkinter window.
            command=self.root.destroy,
        )

        # Place the Exit button below the lesson buttons.
        #
        # The larger top padding separates it from the lesson choices.
        exit_button.pack(
            fill="x",
            pady=(24, 8),
        )


# Define a function that creates and starts the application.
def main():
    """Create the main window and run the application."""

    # Create the main Tkinter window.
    # Every Tkinter application needs one main Tk object.
    root = tk.Tk()

    # Create an object from the PythonCourseApp class.
    # Pass the main window to the class.
    PythonCourseApp(root)

    # Start Tkinter's event loop.
    #
    # The event loop keeps the window open and watches for actions
    # such as button clicks, window resizing, and closing the window.
    root.mainloop()


# Check whether this file is being run directly.
#
# When the user runs "python main_tkinter.py",
# Python sets the special variable __name__ to "__main__".
#
# This prevents the application from starting automatically
# if main_tkinter.py is imported by another Python program.
if __name__ == "__main__":

    # Call the main function to start the course.
    main()