#Import everything from tkinter module
from tkinter import *

#Create a tkinter window
base = Tk()

#Open window wit dimension 100x100
base.geometry('100x100')

#Create a button
btn_1 = Button(base, text = 'Click me!', bd = '5', background= "red", command= base.destroy)
btn_2 = Button(base, text = 'Click me!', bd = '5', background= "yellow", command= base.destroy)

#Set the position of the button on the window
#try side = bottom, right, left

btn_1.pack(side='right')
btn_2.pack(side='top')

base.mainloop()


