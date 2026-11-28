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
