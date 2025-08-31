from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
import random , string

screen = Tk()

screen.config(background = "red")
screen.geometry("700x700")
screen.title("Listboxes")

Label(screen, text = "List of favourite subjects", foreground= "black", background= "red", font="Arial 20 bold underline").place(x = 200, y = 100)


scroll_bar = Scrollbar(screen, orient="vertical")

l = [random.choice(string.ascii_letters) for i in range(10)]
print(l)
favourite_subjects = Listbox(screen, width = 50, height = 5, background="cyan", foreground= "Black", yscrollcommand=scroll_bar.set, activestyle="dotbox")
# for i in range(10):
#subject = input("Enter your favourite subject")
#     favourite_subjects.insert(i, subject)

for i in range(10):
    favourite_subjects.insert(END, l[i])
    
favourite_subjects.pack(side = LEFT, fill = BOTH)
scroll_bar.pack(side=RIGHT, fill = Y)
scroll_bar.config(command=favourite_subjects.yview)

messagebox.showinfo("show info", "information")
messagebox.showwarning("show warning", "waring")
messagebox.showerror("show error", "error")
messagebox.askquestion("ask question", "question")
messagebox.askokcancel("askokcancel", "want to continue")
a = messagebox.askyesno("askyesno", "you found it")
print(a)
messagebox.askretrycancel("askretrycancel", "try again")
screen.mainloop()