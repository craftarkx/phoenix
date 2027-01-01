#in progress
import tkinter as gui
screen = gui.Tk()
screen.state("zoomed") # if this is run on linux, switch to -zoomed
screen.config(bg="black")
logo = gui.Label(text="PHOENIX LAUNCH")
logo.place(x=0,y=0)
