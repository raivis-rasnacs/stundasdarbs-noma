# This code is generated using PyUIbuilder: https://pyuibuilder.com

import os
import tkinter as tk
from tkinter import ttk

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

main = tk.Tk()
main.title("Instrumentu noma")
main.config(bg="#E4E2E2")
main.geometry("712x625")


style = ttk.Style(main)
style.theme_use("clam")

menu = tk.Menu(main)
main.config(menu=menu)

style.configure("vardaievade.TEntry", fieldbackground="#fff", foreground="#000")

vardaievade = ttk.Entry(master=main, style="vardaievade.TEntry")
vardaievade.place(x=26, y=74, width=264, height=37)

style.configure("label.TLabel", background="#E4E2E2", foreground="#000", anchor="w")
label = ttk.Label(master=main, text="Vārds:", style="label.TLabel")
label.configure(anchor="w")
label.place(x=24, y=21, width=80, height=40)

style.configure("label1.TLabel", background="#E4E2E2", foreground="#000", anchor="w")
label1 = ttk.Label(master=main, text="Uzvārds:", style="label1.TLabel")
label1.configure(anchor="w")
label1.place(x=25, y=126, width=80, height=40)

style.configure("uzvardaievade.TEntry", fieldbackground="#fff", foreground="#000")

uzvardaievade = ttk.Entry(master=main, style="uzvardaievade.TEntry")
uzvardaievade.place(x=25, y=175, width=264, height=38)

style.configure("label2.TLabel", background="#E4E2E2", foreground="#000", anchor="w")
label2 = ttk.Label(master=main, text="Personas kods:", style="label2.TLabel")
label2.configure(anchor="w")
label2.place(x=26, y=225, width=127, height=39)

style.configure("pk.TEntry", fieldbackground="#fff", foreground="#000")

pk = ttk.Entry(master=main, style="pk.TEntry")
pk.place(x=25, y=275, width=266, height=38)

style.configure("label3.TLabel", background="#E4E2E2", foreground="#000", anchor="w")
label3 = ttk.Label(master=main, text="Tel. nr.:", style="label3.TLabel")
label3.configure(anchor="w")
label3.place(x=25, y=326, width=127, height=39)

style.configure("telnr.TEntry", fieldbackground="#fff", foreground="#000")

telnr = ttk.Entry(master=main, style="telnr.TEntry")
telnr.place(x=26, y=377, width=267, height=41)

style.configure("nomatajapoga.TButton", background="#E4E2E2", foreground="#000")
style.map("nomatajapoga.TButton", background=[("active", "#E4E2E2")], foreground=[("active", "#000")])

from funkcijas import jauns_nomatajs

nomatajapoga = ttk.Button(
    master=main, 
    text="Pievienot nomātāju", 
    style="nomatajapoga.TButton", 
    command=lambda:jauns_nomatajs(
        vardaievade.get(),
        uzvardaievade.get(),
        pk.get(),
        telnr.get(),
        pazinojums
        )
        )
nomatajapoga.place(x=25, y=426, width=274, height=37)

style.configure("pazinojums.TLabel", background="#E4E2E2", foreground="#000", anchor="w")
pazinojums = ttk.Label(master=main, text="", style="label3.TLabel")
pazinojums.configure(anchor="w")
pazinojums.place(x=25, y=476, width=127, height=39)

main.mainloop()