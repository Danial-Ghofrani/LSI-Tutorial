"""Created a function for showing the results and also a GUI window with TK to create the window and get the entry from the user."""
from tkinter import *
from translator import translator


def show_result():
    word = query.get()
    result = translator(word)
    result_label.config(text=result)



from tkinter import *
from translator import translator


def show_result():
    word = query.get()
    result = translator(word)
    result_label.config(text=result)


mGui = Tk()
mGui.geometry("600x450")
mGui.title("Persian-English Dictionary")

# Colors
cream = "#F5EBDD"
wine_red = "#722F37"
dark_wine = "#541F29"
brown = "#5C4033"
light_cream = "#FFF9F0"

mGui.configure(bg=cream)

query = StringVar()

Label(
    mGui,
    text="Enter your query!",
    font=("Arial", 20, "bold"),
    bg=cream,
    fg=wine_red
).pack(pady=20)

Entry(
    mGui,
    textvariable=query,
    font=("Arial", 20),
    width=25,
    bg=light_cream,
    fg=brown
).pack(pady=15)

result_label = Label(
    mGui,
    text="Translation",
    font=("Arial", 22, "bold"),
    bg=cream,
    fg=brown
)
result_label.pack(pady=20)

Button(
    mGui,
    text="Translate",
    font=("Arial", 16, "bold"),
    bg=wine_red,
    fg="white",
    activebackground=dark_wine,
    activeforeground="white",
    command=show_result,
    width=15
).pack(pady=10)

Button(
    mGui,
    text="Quit",
    font=("Arial", 14),
    bg=brown,
    fg="white",
    activebackground=wine_red,
    activeforeground="white",
    command=mGui.destroy,
    width=15
).pack(pady=10)

mGui.mainloop()
