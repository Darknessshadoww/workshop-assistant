from tkinter import *
from datetime import date

root = Tk()
root.title('Workshop Participant Greeting')
root.geometry('400x300')

lbl = Label(text="Welcome to the Workshop!", fg="white", bg="#072F5F", height=1, width=300)
name_lbl = Label(text="Participant Name", bg="#3895D3")
name_entry = Entry()

def check_in():
    name = name_entry.get()
    greet = "Hello " + name + "!\n"
    message = "You are checked in for today's workshop.\nDate: "
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

text_box = Text(height=4)
btn = Button(text="Check In", command=check_in, height=1, bg="#1261A0", fg='white')

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

root.mainloop()