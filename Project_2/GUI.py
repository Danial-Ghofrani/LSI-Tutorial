
from tkinter import *
from translator import translator


def show_result():
    word = query.get()
    result = translator(word)
    result_label.config(text=result)


mGui = Tk()
mGui.geometry("400x300")
mGui.title("Persian-English Dictionary")

query = StringVar()

Label(mGui, text="Enter your query!").pack(pady=10)

Entry(mGui, textvariable=query, font=("Arial", 14)).pack(pady=10)

result_label = Label(mGui, text="Translation")
result_label.pack(pady=10)

Button(mGui, text="Translate", command=show_result).pack(pady=10)

Button(mGui, text="Quit", command=mGui.destroy).pack(pady=10)

mGui.mainloop()

