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
