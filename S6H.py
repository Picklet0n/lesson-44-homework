from tkinter import *
from tkinter import messagebox
import random
possible_actions = ["rock","paper","scissors"]
computerchoice = random.choice(possible_actions)
def check():
    global status
    status = "NA"
    if choice.get() == computerchoice:
        status = "tied"
    if choice.get() == "rock" and computerchoice == "paper":
        status = "lost"
    if choice.get() == "rock" and computerchoice == "scissors":
        status = "won"
    if choice.get() == "paper" and computerchoice == "rock":
        status = "won"
    if choice.get() == "paper" and computerchoice == "scissors":
        status = "lost"
    if choice.get() == "scissors" and computerchoice == "paper":
        status = "won"
    if choice.get() == "scissors" and computerchoice == "rock":
        status = "lost"
def message():
    messagebox.showinfo(f"You {status} at rock paper scissors.",)
    #messagebox.showinfo(f"The computer chose {computerchoice}")

root = Tk()
root.title("Rock Paper Scissors")
root.geometry("1000x1000")
label = Label(root,text="Enter rock paper or scissors below")
choice = Entry(root)
button = Button(root,text="Submit",command=check)
btn = Button(root, text ="Show Result",command=message)
label.pack()
choice.pack()
button.pack()
btn.pack()
root.mainloop()