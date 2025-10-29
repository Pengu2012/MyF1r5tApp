from tkinter import * #import libary
window =Tk() # creates window
window.geometry("400x600") # sizes window
window.title("Myfirstapp") # names window
window.config(background="pink")


heading =  Label(window,text = "Welcome to my app", bg = "blue", font = ("Arial", 30) )
heading.place(x =25 , y = 0)
name = Label(window,text= "Fill in your name", bg = "sky blue", font =("Arial", 15))
name.place(x=50,y=150)
age = Label(window,text= "Fill in your age", bg = "sky blue", font =("Arial", 15))
age.place(x=60,y=250)
nameentry = Entry(window, width = 30)
nameentry.place(x=200, y=155)
ageentry = Entry(window, width = 30)
ageentry.place(x=200, y=255)
submitbutton = Button(window, text = "Click me to submit!", command = window.destroy)
submitbutton.place(x=150 ,y= 500)
window.mainloop()
