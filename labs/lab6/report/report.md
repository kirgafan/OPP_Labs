<div style="line-height: 1.25; page-break-after: always;">
<div style="text-align: center; font-size: 24px; margin-top: 28px;">
<p style="margin: 0 0 10px;">Міністерство освіти і науки України</p>
<p style="margin: 0 0 10px;">Національний технічний університет України</p>
<p style="margin: 0 0 10px;">«Київський політехнічний інститут імені Ігоря Сікорського»</p>
<p style="margin: 0 0 10px;">Факультет інформатики та обчислювальної техніки</p>
<p style="margin: 0 0 10px;">Кафедра обчислювальної техніки</p>
</div>

<div style="text-align: center; margin-top: 56px;">

<h1 style="font-size: 22px;">Лабораторна робота №6</h1>

<h2 style="font-size: 22px;">з дисципліни «Об'єктно-орієнтоване програмування»</h2>

<h3 style="font-size: 22px; margin-top: 8px;">на тему</h3>

<h2 style="font-size: 22px;">«Побудування програмної системи з множини об'єктів, керованих повідомленнями»</h2>

</div>

<div style="text-align: right; margin-top: 52px; font-size: 18px;">

<strong>Виконав:</strong><br>
Кузнецов Кирило Олексійович<br>
студент групи IM-о51<br>
номер у списку групи: 5<br><br>

<strong>Перевірив:</strong><br>
Рекечинський Дмитро Олександрович

</div>

<div style="text-align: center; margin-top: 58px; font-size: 20px;">

Київ 2026

</div>

</div>

---

## Завдання

1. Створити у середовищі Microsoft Visual Studio проєкт Python.
2. Написати вихідний текст програми згідно варіанту завдання.
3. Запустити програму і переконатися, що вона працює.
4. Перевірити роботу програми. Налагодити програму.
5. Проаналізувати та прокоментувати результати та вихідний текст програми.
6. Оформити звіт.

---

## Завдання згідно варіанту

Мій номер у списку Ж = 5, тому варіант 1 (5 mod 4 = 1). У Lab6 відкриваю меню «Робота» й обираю «Виконати». У діалозі вводжу додатне ціле n та дві цілі межі Min і Max, де Min ≤ Max. Після натискання кнопки програми працюють самі.

Lab6 записує номер запиту й параметри в task.txt. Object2 читає їх і заповнює матрицю n × n цілими числами від Min до Max. Показує матрицю у своєму вікні й записує ті самі числа текстом у буфер обміну.

Object3 читає матрицю з буфера обміну. Щоб знайти визначник, методом Гауса роблю нулі під діагоналлю і перемножую елементи на діагоналі. При діленні користуюся Fraction, щоб дроби лишалися точними.

Lab6 розставляє вікна так, щоб усі три було видно. Якщо натиснути «Виконати» ще раз, менеджер використовує відкриті процеси. Якщо одне з вікон закрили, запускає його знову. Коли закриваю Lab6, обидва дочірні вікна теж закриваються.

---

## Вихідний текст програми

### lab6.py

```python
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
```

### object2.py

```python
import os
import random
import sys
import tkinter as tk


def build_matrix(n, minimum, maximum):
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(random.randint(minimum, maximum))
        matrix.append(row)
    return matrix


def matrix_text(matrix):
    width = 1
    for row in matrix:
        for value in row:
            width = max(width, len(str(value)))

    lines = []
    for row in matrix:
        cells = []
        for value in row:
            cells.append(str(value).rjust(width))
        lines.append("  ".join(cells))
    return "\n".join(lines)


def main(task_path, position, first_run):
    win = tk.Tk()
    win.title("Object2")
    win.geometry(position)
    session = os.path.basename(os.path.dirname(task_path))
    last_run = int(first_run) - 1

    title = tk.Label(win, text="Очікую параметри матриці")
    title.pack(pady=8)
    frame = tk.Frame(win)
    frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
    view = tk.Text(frame, wrap="none", font="TkFixedFont", state="disabled")
    vertical = tk.Scrollbar(frame, orient="vertical", command=view.yview)
    horizontal = tk.Scrollbar(frame, orient="horizontal", command=view.xview)
    view.config(yscrollcommand=vertical.set, xscrollcommand=horizontal.set)
    view.grid(row=0, column=0, sticky="nsew")
    vertical.grid(row=0, column=1, sticky="ns")
    horizontal.grid(row=1, column=0, sticky="ew")
    frame.grid_rowconfigure(0, weight=1)
    frame.grid_columnconfigure(0, weight=1)

    def tick():
        nonlocal last_run
        win.after(120, tick)
        try:
            with open(task_path, encoding="utf-8") as file:
                run_text, n_text, min_text, max_text = file.read().split()
            number = int(run_text)
            n = int(n_text)
            minimum = int(min_text)
            maximum = int(max_text)
        except (OSError, ValueError):
            return
        if number <= last_run:
            return

        matrix = build_matrix(n, minimum, maximum)
        text = matrix_text(matrix)
        header = f"MATRIX {session} {number} {n}"
        try:
            win.clipboard_clear()
            win.clipboard_append(header + "\n" + text)
        except tk.TclError:
            return

        title.config(text=f"Матриця {n} × {n} (запит {number})")
        view.config(state="normal")
        view.delete("1.0", "end")
        view.insert("1.0", text)
        view.config(state="disabled")
        win.deiconify()
        last_run = number

    tick()
    win.mainloop()


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("Object2 запускається з менеджера lab6.py.")
    main(sys.argv[1], sys.argv[2], sys.argv[3])
```

### object3.py

```python
import os
import sys
import tkinter as tk
from fractions import Fraction


def determinant(matrix):
    m = []
    for row in matrix:
        copy = []
        for value in row:
            copy.append(Fraction(value))
        m.append(copy)
    n = len(m)
    result = 1

    # Метод Гауса: отримую нулі під діагоналлю та перемножую діагональні елементи.
    for k in range(n):
        if m[k][k] == 0:
            for i in range(k + 1, n):
                if m[i][k] != 0:
                    m[k], m[i] = m[i], m[k]
                    result = -result
                    break
        pivot = m[k][k]
        if pivot == 0:
            return 0
        result *= pivot

        for i in range(k + 1, n):
            if m[i][k] == 0:
                continue
            factor = m[i][k] / pivot
            for j in range(k + 1, n):
                m[i][j] -= factor * m[k][j]
            m[i][k] = 0

    return int(result)


def parse_matrix(text, session, last_run):
    lines = text.splitlines()
    if not lines:
        return None
    header = lines[0].split()
    if len(header) != 4 or header[:2] != ["MATRIX", session]:
        return None
    try:
        number = int(header[2])
        n = int(header[3])
        if number <= last_run or n < 1 or len(lines) != n + 1:
            return None
        matrix = []
        for line in lines[1:]:
            cells = line.split()
            if len(cells) != n:
                return None
            row = []
            for value in cells:
                row.append(int(value))
            matrix.append(row)
    except ValueError:
        return None
    return number, matrix


def main(task_path, position, first_run):
    win = tk.Tk()
    win.title("Object3")
    win.geometry(position)
    session = os.path.basename(os.path.dirname(task_path))
    last_run = int(first_run) - 1
    previous_text = ""

    title = tk.Label(win, text="Очікую матрицю з буфера обміну")
    title.pack(pady=12)
    result = tk.Text(win, height=4, wrap="char", font=("Segoe UI", 16), state="disabled")
    result.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def tick():
        nonlocal last_run, previous_text
        win.after(120, tick)
        try:
            text = win.clipboard_get()
        except tk.TclError:
            return
        if text == previous_text:
            return
        previous_text = text
        parsed = parse_matrix(text, session, last_run)
        if parsed is None:
            return

        last_run, matrix = parsed
        value = determinant(matrix)
        title.config(text=f"Визначник матриці (запит {last_run})")
        result.config(state="normal")
        result.delete("1.0", "end")
        try:
            result.insert("1.0", str(value))
        except ValueError:
            result.insert("1.0", "Значення завелике для виведення.")
        result.config(state="disabled")
        win.deiconify()

    tick()
    win.mainloop()


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("Object3 запускається з менеджера lab6.py.")
    main(sys.argv[1], sys.argv[2], sys.argv[3])
```

---

## Діаграми

### Схема послідовності повідомлень

Схему читаю згори донизу, від запуску до виходу. Object2 за таймером перевіряє файл, а Object3 перевіряє буфер обміну.

```
 Lab6        task.txt          Object2        Буфер обміну           Object3
   │             │                │                 │                   │
   ├───── запуск за потреби ──────→                 │                   │
   ├──────────────────────── запуск за потреби ─────────────────────────→
   ├─── запис ───→                │                 │                   │
   │             ├─── читання ────→                 │                   │
   │             │                ├── запис MATRIX ─→                   │
   │             │                │                 ├── читання MATRIX ─→
   ├───────── завершення ─────────→                 │                   │
   ├──────────────────────────── завершення ────────────────────────────→
```

У task.txt першим іде номер запиту, потім n, Min і Max. При виході Lab6 завершує обидва процеси й видаляє тимчасову папку сеансу.

---

## Скріншоти

На скріншотах приклад запуску з n = 4, Min = -8 і Max = 8. Для матриці з рисунка 3 отримав визначник -1229.

### Рис. 1. Початкове вікно менеджера Lab6

<img src="screenshots/manager_window.png" style="width: 100%; max-width: 800px;">

_Рис. 1. Початкове вікно менеджера Lab6_

### Рис. 2. Вікна Lab6, Object2 та Object3 після виконання запиту

<img src="screenshots/three_windows.png" style="width: 100%; max-width: 800px;">

_Рис. 2. Вікна Lab6, Object2 та Object3 після виконання запиту_

### Рис. 3. Матриця 4 × 4 у вікні Object2

<img src="screenshots/object2_matrix.png" style="width: 100%; max-width: 800px;">

_Рис. 3. Матриця 4 × 4 у вікні Object2_

### Рис. 4. Обчислений визначник у вікні Object3

<img src="screenshots/object3_det.png" style="width: 100%; max-width: 800px;">

_Рис. 4. Обчислений визначник у вікні Object3_

---

## Висновки

Перевірив, що Object3 отримує через буфер обміну ті самі числа, які показує Object2. Двічі виконав запит з однаковими параметрами. Номер змінився, а вікна лишилися ті самі.

Закрив одне дочірнє вікно й запустив ще один запит. Вікно відкрилося знову. Після виходу з Lab6 обидва процеси завершилися.
