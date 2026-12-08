import tkinter as tk
from tkinter import messagebox, simpledialog
from .config import load_config
from .ai import ask
from .research import search_github
from . import files

GREETING = "Привет! Я Sirius. Начинаю работу"

def launch():
    config = load_config()
    root = tk.Tk()
    root.title("Sirius")
    root.geometry("760x560")

    output = tk.Text(root, wrap="word", state="disabled")
    output.pack(fill="both", expand=True, padx=10, pady=10)

    entry = tk.Entry(root)
    entry.pack(fill="x", padx=10, pady=(0, 8))

    def show(text):
        output.configure(state="normal")
        output.insert("end", text + "\n\n")
        output.see("end")
        output.configure(state="disabled")

    def send():
        prompt = entry.get().strip()
        if not prompt:
            return
        entry.delete(0, "end")
        show("Вы: " + prompt)
        try:
            show("Sirius: " + ask(prompt, config))
        except Exception as exc:
            show("Ошибка подключения: " + str(exc))

    def github():
        query = simpledialog.askstring("GitHub", "Что искать?")
        if query:
            try:
                show("GitHub:\n" + search_github(query))
            except Exception as exc:
                messagebox.showerror("Ошибка GitHub", str(exc))

    def save():
        name = simpledialog.askstring("Сохранить файл", "Имя файла в workspace (например notes.txt):")
        if not name:
            return
        content = simpledialog.askstring("Содержимое", "Текст для сохранения:")
        if content is None:
            return
        try:
            show(files.write_text(name, content))
        except Exception as exc:
            messagebox.showerror("Ошибка файла", str(exc))

    buttons = tk.Frame(root)
    buttons.pack(fill="x", padx=10, pady=(0, 10))
    tk.Button(buttons, text="Отправить", command=send).pack(side="left")
    tk.Button(buttons, text="Поиск GitHub", command=github).pack(side="left", padx=6)
    tk.Button(buttons, text="Сохранить текст", command=save).pack(side="left")

    entry.bind("<Return>", lambda event: send())
    show(GREETING)
    root.mainloop()
