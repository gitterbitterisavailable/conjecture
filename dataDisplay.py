import tkinter as tk
import conjecture
from turtle import RawTurtle
from tkinter.constants import E, S, W


class Application(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack()
        self.create_widgets()
        self.master.title("VR-1")

    def create_widgets(self):
        # reset drawing widget
        self.restall = tk.Button(self)
        self.restall["text"] = "reset drawing"
        self.restall["command"] = self.resetALLturd
        self.restall.grid(row=2, sticky=W, ipadx=10, ipady=5)

        self.resetTurtle = tk.Button(self)
        self.resetTurtle["text"] = "reset to redraw \n (will auto draw input number)"
        self.resetTurtle["command"] = self.resetTurd
        self.resetTurtle.grid(row=2, ipadx=10, ipady=5)

        # quit widget
        self.quit = tk.Button(self, text="QUIT", fg="red", command=self.master.destroy, bd=5)
        self.quit.grid(row=1, sticky=W)

        # input widget
        self.userinput = tk.Entry(self, bd=10)
        self.userinput["text"] = "Input Number(hit return)"
        self.userinput.bind("<Key-Return>", self.listen)
        self.userinput.grid(sticky=S)

        self.contents = tk.StringVar()
        self.contentsInt = tk.IntVar()
        self.contents.set("enterTOstart")
        self.userinput["textvariable"] = self.contents

        # turtle canvas widget
        canvaswid = 1000
        canvashi = 1000
        fac = tk.Canvas(self, width=canvaswid, height=canvashi)
        fac.grid(sticky=E)
        self.turd = RawTurtle(fac)
        self.turd.pensize(5)
        # Performance: disable turtle animation and use manual screen updates
        self.screen = self.turd.getscreen()
        self.screen.tracer(0, 0)
        self.turd.speed(0)
        self.turd.hideturtle()

    def listen(self, event):
        try:
            c = int(self.contents.get())
        except ValueError:
            return
        sequence = conjecture.collatz(c)
        self.turd.pendown()
        for value in sequence:
            self.turd.right(value)
            self.turd.forward(value)
        self.screen.update()

    # reset functions
    def resetALLturd(self):
        self.turd.penup()
        self.turd.clear()
        self.turd.home()
        self.screen.update()

    def resetTurd(self):
        self.turd.penup()
        self.turd.clear()
        self.turd.home()
        # redraw process
        try:
            c = int(self.contents.get())
        except ValueError:
            return
        sequence = conjecture.collatz(c)
        self.turd.pendown()
        for value in sequence:
            self.turd.right(value)
            self.turd.forward(value)
        self.screen.update()


if __name__ == "__main__":
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()
