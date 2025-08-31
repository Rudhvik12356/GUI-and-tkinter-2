from tkinter import *
from tkinter import messagebox
from tkinter.ttk import *

screen = Tk()

screen.geometry("700x700")
screen.config(background="white")
screen.title("Food Review")

Label(screen, text="Food Review", foreground="Black", background="White", font = "Arial 20 bold underline").place(x = 250, y = 50)

frame1 = Frame(screen, width = 100, height = 100, border= 10, relief="ridge")
frame1.place(x = 175, y = 125)

frame2 = Frame(screen , width = 100, height = 100, border = 10, relief="ridge")
frame2.place(x = 175, y= 265)

frame3 = Frame(screen, width = 100, height= 100, border = 10, relief = "ridge")
frame3.place(x = 175, y = 410)

Label(screen, text = "Did you like the food? Rate it out of 5", foreground="black", background="white", font = "Arial 10 bold").place(x = 225, y=100)

progress_bar = Progressbar(frame1, orient="horizontal", length=300, mode="indeterminate")
progress_bar.pack(side = BOTTOM)

def progessButton():
    progress_bar["value"]+=20
def progressButton1():
    progress_bar1["value"]+=20
def progressButton2():
    progress_bar2["value"]+=20
    
Label(screen, text = "Email: ", foreground="Black", background="White", font="Arial 10 bold").place(x = 195, y = 550)
Label(screen, text = "Password: ", foreground="Black", background="White", font="Arial 10 bold").place(x = 195, y = 575)

def login():
    u = user.get()
    p = password.get()
    
    if u == "Rudhvik" and p == "Rudhvik123":
        Label(screen, text = "You have submitted this review in", foreground = "black", background = "white").pack()
        messagebox.showinfo("Login Message", "You have submitted in succesfully. You can close this page")
    else:
        Label(screen, text = "Username and/or password is incorrect", foreground = "black", background = "white").pack()
        messagebox.showwarning("Error Message", "Enter Valid Credintials Again")    
    
user = Entry(screen, width=30, justify="center")
user.place(x = 275, y=550)

password = Entry(screen, width = 30, justify = "center")
password.place(x = 275, y=575)
    
progess_button = Button(frame1, text="Press", command=progessButton).pack(side=TOP)

Label(screen, text="0", foreground="Black", background="White", font = "Arial 10 bold").place(x = 195, y = 195)
Label(screen, text="1", foreground="Black", background="White", font = "Arial 10 bold").place(x= 250, y = 195)
Label(screen, text="2", foreground="Black", background="White", font = "Arial 10 bold").place(x= 305, y = 195)
Label(screen, text="3", foreground="Black", background="White", font = "Arial 10 bold").place(x= 360, y = 195)
Label(screen, text="4", foreground="Black", background="White", font = "Arial 10 bold").place(x= 415, y = 195)
Label(screen, text="5", foreground="Black", background="White", font = "Arial 10 bold").place(x= 470, y = 195)

Label(screen, text = "Did you like the sanitation? Rate it out of 5", foreground="Black", background="White", font = "Arial 10 bold").place(x = 205, y= 240)

progress_bar1 = Progressbar(frame2, orient="horizontal", length=300, mode="indeterminate")
progress_bar1.pack(side = BOTTOM)

progess_button1 = Button(frame2, text="Press", command=progressButton1).pack(side=TOP)

Label(screen, text = "0", foreground="Black", background="White", font = "Arial 10 bold").place(x = 195, y= 335)
Label(screen, text = "1", foreground="Black", background="White", font = "Arial 10 bold").place(x = 250, y= 335)
Label(screen, text = "2", foreground="Black", background="White", font = "Arial 10 bold").place(x = 305, y= 335)
Label(screen, text = "3", foreground="Black", background="White", font = "Arial 10 bold").place(x = 360, y= 335)
Label(screen, text = "4", foreground="Black", background="White", font = "Arial 10 bold").place(x = 415, y= 335)
Label(screen, text = "5", foreground="Black", background="White", font = "Arial 10 bold").place(x = 470, y= 335)

Label(screen, text = "Did you like the hospitality? Rate it out of 5", foreground="Black", background="White", font = "Arial 10 bold").place(x = 205, y  = 375)

progress_bar2 = Progressbar(frame3, orient="horizontal", length=300, mode="indeterminate")
progress_bar2.pack(side = BOTTOM)

progess_button2 = Button(frame3, text = "Press", command=progressButton2).pack(side = TOP)

Label(screen, text= "0", foreground="Black", background="white", font="Arial 10 bold").place(x = 195, y= 480)
Label(screen, text= "1", foreground="Black", background="white", font="Arial 10 bold").place(x = 250, y= 480)
Label(screen, text= "2", foreground="Black", background="white", font="Arial 10 bold").place(x = 305, y= 480)
Label(screen, text= "3", foreground="Black", background="white", font="Arial 10 bold").place(x = 360, y= 480)
Label(screen, text= "4", foreground="Black", background="white", font="Arial 10 bold").place(x = 415, y= 480)
Label(screen, text= "5", foreground="Black", background="white", font="Arial 10 bold").place(x = 470, y= 480)

submitButton = Button(screen, text = "Submit", command = login)
submitButton.place(relx = 0.5, rely = 0.9, anchor="center" )

screen.mainloop()