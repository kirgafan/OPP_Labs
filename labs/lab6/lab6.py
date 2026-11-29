import os
import subprocess
import sys
import tempfile
import tkinter as tk


class Lab6:
    def __init__(self):
        self.win = tk.Tk()
        self.win.title("Lab6")
        self.here = os.path.dirname(os.path.abspath(__file__))
        self.session = tempfile.TemporaryDirectory(prefix="lab6-")
        self.task_path = os.path.join(self.session.name, "task.txt")
        self.workers = {}
        self.run_no = 0
        self.positions = self.place_windows()

        menu = tk.Menu(self.win)
        work = tk.Menu(menu, tearoff=0)
        work.add_command(label="Виконати", command=self.open_dialog)
        menu.add_cascade(label="Робота", menu=work)
        self.win.config(menu=menu)

        tk.Label(self.win, text="Матриця та її визначник").pack(pady=(24, 12))
        self.status = tk.Label(self.win, text="Відкрийте Робота → Виконати")
        self.status.pack(pady=8)

    def place_windows(self):
        screen_width = self.win.winfo_screenwidth()
        matrix_height = min(420, self.win.winfo_screenheight() - 150)
        manager_width = min(320, (screen_width - 72) // 2)
        self.win.geometry(f"{manager_width}x180+24+40")

        matrix_x = 24 + manager_width + 20
        matrix_width = min(500, screen_width - matrix_x - 32)
        matrix_position = f"{matrix_width}x{matrix_height}+{matrix_x}+40"
        if screen_width >= matrix_x + matrix_width + manager_width + 52:
            result_position = f"{manager_width}x200+{matrix_x + matrix_width + 20}+40"
        else:
            result_position = f"{manager_width}x200+24+280"
        return {"object2.py": matrix_position, "object3.py": result_position}

    def run_task(self, n, minimum, maximum):
        number = self.run_no + 1
        for script, position in self.positions.items():
            process = self.workers.get(script)
            if process is None or process.poll() is not None:
                flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
                self.workers[script] = subprocess.Popen(
                    [sys.executable, os.path.join(self.here, script),
                     self.task_path, position, str(number)],
                    creationflags=flags,
                )

        # Object2 бачить нове завдання лише після запису всіх параметрів.
        draft = self.task_path + ".tmp"
        with open(draft, "w", encoding="utf-8") as file:
            print(number, n, minimum, maximum, file=file)
        os.replace(draft, self.task_path)
        self.run_no = number
        self.status.config(text=f"Запит {number} надіслано. Розмір матриці {n} × {n}.")

    def open_dialog(self):
        dialog = tk.Toplevel(self.win)
        dialog.title("Параметри")
        dialog.transient(self.win)
        dialog.resizable(False, False)

        fields = []
        for row, name in enumerate(("n", "Min", "Max")):
            tk.Label(dialog, text=name).grid(row=row, column=0, padx=10, pady=6, sticky="w")
            entry = tk.Entry(dialog, width=16)
            entry.grid(row=row, column=1, padx=10)
            fields.append(entry)
        message = tk.Label(dialog, fg="firebrick", wraplength=260)
        message.grid(row=3, column=0, columnspan=2)

        def submit(event=None):
            try:
                n = int(fields[0].get())
                minimum = int(fields[1].get())
                maximum = int(fields[2].get())
            except ValueError:
                message.config(text="Введіть цілі числа.")
                return
            if n < 1:
                message.config(text="n має бути додатним.")
                return
            if minimum > maximum:
                message.config(text="Min має бути не більшим за Max.")
                return

            try:
                self.run_task(n, minimum, maximum)
            except OSError:
                message.config(text="Не вдалося передати завдання. Повторіть спробу.")
                return
            dialog.destroy()

        def cancel(event=None):
            dialog.destroy()

        buttons = tk.Frame(dialog)
        buttons.grid(row=4, column=0, columnspan=2, padx=10, pady=10)
        tk.Button(buttons, text="Виконати", width=12, command=submit).pack(side="left", padx=5)
        tk.Button(buttons, text="Відміна", width=10, command=cancel).pack(side="left", padx=5)
        dialog.bind("<Return>", submit)
        dialog.bind("<Escape>", cancel)
        dialog.grab_set()
        fields[0].focus_set()

    def run(self):
        try:
            self.win.mainloop()
        finally:
            for process in self.workers.values():
                if process.poll() is None:
                    process.terminate()
            for process in self.workers.values():
                process.wait()
            self.session.cleanup()


if __name__ == "__main__":
    Lab6().run()

# Запуск з кореня репозиторію: python labs/lab6/lab6.py
