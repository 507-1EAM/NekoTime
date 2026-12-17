from tkinter import *
from datetime import datetime
import sys
from pathlib import Path

def get_asset(path: str) -> Path:
    if getattr(sys, "frozen", False):
        base_dir = Path(sys._MEIPASS)
    else:
        base_dir = Path(__file__).resolve().parent
    return base_dir / path

root = Tk()
root.title("NekoTime")
root.resizable(False, False)
root.attributes("-topmost", True)
root.update_idletasks()
canvas = Canvas(bg="black", width=250, height=130, highlightthickness=0)
canvas.pack(anchor=CENTER, expand=1)
root.wm_attributes("-alpha", "0.6")
zero = PhotoImage(file=get_asset("digits/0.gif"))
one = PhotoImage(file=get_asset("digits/1.gif"))
two = PhotoImage(file=get_asset("digits/2.gif"))
three = PhotoImage(file=get_asset("digits/3.gif"))
four = PhotoImage(file=get_asset("digits/4.gif"))
five = PhotoImage(file=get_asset("digits/5.gif"))
six = PhotoImage(file=get_asset("digits/6.gif"))
seven = PhotoImage(file=get_asset("digits/7.gif"))
eight = PhotoImage(file=get_asset("digits/8.gif"))
nine = PhotoImage(file=get_asset("digits/9.gif"))
digits = [zero, one, two, three, four, five, six, seven, eight, nine]
def draw():
    canvas.delete("all")
    time = datetime.now().strftime("%H:%M")
    canvas.create_image(10,10, anchor=NW, image=digits[int(time[0])])
    canvas.create_image(60,10, anchor=NW, image=digits[int(time[1])])
    canvas.create_text(120, 50, text=":", fill="white", font=("Arial", 50, "bold"))
    canvas.create_image(140,10, anchor=NW, image=digits[int(time[3])])
    canvas.create_image(200,10, anchor=NW, image=digits[int(time[4])])
draw()

def update():
    draw()
    root.after(1000, update)

update()
root.mainloop()