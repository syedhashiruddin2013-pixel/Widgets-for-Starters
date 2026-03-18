from tkinter import *
from datetime import date

root=Tk()
root.title("Widgets in tkinter GUI")
root.geometry("400x300")

label=Label(text="Hey There", fg="White",bg="blue",height=1,width=300)
label.pack()

label1=Label(text="Full Name")
label.pack()

name_entry=Entry()
name_entry.pack()

def display():
    name=name_entry.get()
    greeting="Hello"+name + "\n"
    msg="todays date is :"

    text_box.insert(END,greeting)
    text_box.insert(END,msg)
    text_box.insert(END,date.today())

button=Button(text="Begin",command=display)
button.pack()

text_box=Text(height=3)
text_box.pack()

root.mainloop()