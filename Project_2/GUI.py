
from tkinter import *
from translator import translator


def show_result():
    """Created a function for showing the results and also a GUI window with TK to create the window and get the entry from the user."""

    word = query.get()  #gets the word entered by the user
    result = translator(word)  #send the word to our translator function
    result_label.config(text=result)  #show the translation in the result label   # Config is a Tkinter method used to change the properties of an existing widget.


mGui = Tk()  # Creates the main GUI window
mGui.geometry("600x450")  # Sets the size of the window
mGui.title("Persian-English Dictionary")  # Sets the title of the window

# Defining the colors
cream = "#F5EBDD"
wine_red = "#722F37"
dark_wine = "#541F29"
brown = "#5C4033"
light_cream = "#FFF9F0"

mGui.configure(bg=cream)  #background color of the window

query = StringVar()  #special Tkinter variable used to store and manage strings inside GUI widgets.

# here we make a label to tell the user to enter a word
Label(
    mGui,
    text="Enter your query!",
    font=("Arial", 20, "bold"),
    bg=cream,
    fg=wine_red     # fg = foreground (text color)
).pack(pady=20)  # Displays the label and adds spacing

# Creates an entry box where the user can type their word
Entry(
    mGui,
    textvariable=query,  # Connects the entry box to our query variable
    font=("Arial", 20),
    width=25,
    bg=light_cream,
    fg=brown
).pack(pady=15)  # Displays the box and adds vertical spacing top bottom position

# Creates a label where the translation will be displayed
result_label = Label(
    mGui,
    text="Translation",
    font=("Arial", 22, "bold"),
    bg=cream,
    fg=brown
)
result_label.pack(pady=20)  # Displays the result label

# Creates a button that runs the show_result function when clicked
Button(
    mGui,
    text="Translate",
    font=("Arial", 16, "bold"),
    bg=wine_red,
    fg="white",
    activebackground=dark_wine,
    activeforeground="white",
    command=show_result,  # Calls show_result when the button is clicked
    width=15
).pack(pady=10)

# Creates a button to close the GUI window
Button(
    mGui,
    text="Quit",
    font=("Arial", 14),
    bg=brown,
    fg="white",
    activebackground=wine_red,
    activeforeground="white",
    command=mGui.destroy,  # Closes the main window
    width=15
).pack(pady=10)

mGui.mainloop()  # Keeps the GUI window running until the user closes it

