import tkinter as tk
from tkinter import ttk
import json

def wczytaj():
    try:
        with open("zadania.json", "r") as file:
            dane = json.load(file)
        for zadanie in dane:
            tekst = zadanie["text"]
            if zadanie["done"]:
                tekst = "✓" + tekst
            lista.insert(tk.END, tekst)
        liczba()
    except FileNotFoundError:
        pass

def zapisz():
    dane = []
    for i in range(lista.size()):
        tekst = lista.get(i)
        dane.append({
            "text": tekst.replace("✓", ""),
            "done": tekst.startswith("✓")
        })
    with open("zadania.json", "w") as file:
        json.dump(dane, file)

app = tk.Tk()
app.width = 400
app.height = 600
screen_width = app.winfo_screenwidth()
screen_height = app.winfo_screenheight()
left = int((screen_width/2) - (app.width/2))
top = int((screen_height/2) - (app.height/2))
app.geometry(f"{app.width}x{app.height}+{left}+{top}")
app.minsize(100, 150)
app.bind("<Escape>" , lambda e: app.quit())
app.title("To-Do List")
app.iconbitmap("tik.ico")

def button_func(event = None):

    if wpis.get().strip():
        lista.insert(tk.END, wpis.get().strip())
        liczba()
        zapisz()
        wpis.delete(0, tk.END)
    else:
        wpis.delete(0, tk.END)

def lista_func(event):
    zaznaczone = lista.curselection()
    if zaznaczone:
        i = zaznaczone[0]
        tekst = lista.get(i)
        if tekst.startswith("✓"):
            nowy = tekst.replace("✓", "")
        else:
            nowy = "✓" + tekst
        lista.delete(i)
        lista.insert(i, nowy)
        liczba()
        zapisz()
def usun(event):
    zaznaczone = lista.curselection()
    if zaznaczone:
        lista.delete(zaznaczone[0])
        liczba()
        zapisz()

frame = tk.Frame(app, width=370, height=30)
frame.pack(pady = 10)

wpis = tk.Entry(frame, width = 25, font=("Arial", 20))
wpis.pack()
wpis.bind("<Return>", button_func)
wpis.focus_set()

button = ttk.Button(frame, text="Dodaj", command = button_func)
button.pack()

lista = tk.Listbox(app, width = 30, height = 18)
lista.config(font = ("Arial", 16))
lista.bind("<Double-Button-1>", lista_func)
lista.pack()
lista.bind("<Delete>", usun)


def liczba():
    wszystkie = lista.size()
    pozostale = 0
    for i in range(wszystkie):
        tekst = lista.get(i)
        if tekst.startswith("✓"):
            pozostale += 1
    label.config(text = f"Liczba zadań: {wszystkie} "
                               f"\n Wykonane: {pozostale}")

label = tk.Label(app, text = "Liczba zadań: 0 "
                             "\n Wykonane: 0")
label.pack(pady = 5)

wczytaj()

app.mainloop()