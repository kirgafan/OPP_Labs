import csv
import os
from tkinter import *
from tkinter import messagebox
from tkinter import filedialog

from table_win import MyTable


class MyEditor:
    def __init__(self):
        self.figures = []
        self.N = 106
        self.tools = []
        self.mode = None
        self.startx = 0
        self.starty = 0
        self.dragging = False
        self.tip = None
        self.tips = {}
        self.imgs = []
        self.checks = {}
        self.win = None
        self.c = None
        self.table = None
        self.selected = None

    def build(self, tools):
        self.tools = tools
        self.mode = tools[0][0].label
        self.win = Tk()
        self.win.title("Lab5")
        self.win.geometry("820x580+40+30")
        self.win.protocol("WM_DELETE_WINDOW", self.close_app)

        here = os.path.dirname(os.path.abspath(__file__))
        self.panel = Frame(self.win)
        self.panel.pack(side=TOP, fill=X)

        for shape_type, icon in tools:
            self.add_button(os.path.join(here, icon), shape_type.label)

        self.status = Label(self.win, text="", anchor=W)
        self.status.pack(side=BOTTOM, fill=X)
        self.c = Canvas(self.win, bg="#d0d0d0")
        self.c.pack(fill=BOTH, expand=True)
        self.c.bind("<ButtonPress-1>", self.on_down)
        self.c.bind("<B1-Motion>", self.on_move)
        self.c.bind("<ButtonRelease-1>", self.on_up)

        menu = Menu(self.win)
        m_file = Menu(menu, tearoff=0)
        m_file.add_command(label="Відкрити", command=self.load_file)
        m_file.add_command(label="Зберегти", command=self.save_file)
        m_file.add_command(label="Вихід", command=self.close_app)
        menu.add_cascade(label="Файл", menu=m_file)

        self.m_obj = Menu(menu, tearoff=0, postcommand=self.on_menu)
        for shape_type, _ in self.tools:
            self.add_item(shape_type.label)
        menu.add_cascade(label="Об'єкти", menu=self.m_obj)
        menu.add_command(label="Таблиця", command=self.toggle_table)

        m_help = Menu(menu, tearoff=0)
        m_help.add_command(label="Про програму", command=self.about)
        menu.add_cascade(label="Довідка", menu=m_help)
        self.win.config(menu=menu)
        self.on_menu()

    def run(self, tools):
        self.build(tools)
        self.win.mainloop()

    def add_item(self, name):
        v = IntVar(value=0)
        self.checks[name] = v

        def click():
            self.set_mode(name)

        self.m_obj.add_checkbutton(label=name, variable=v, command=click)

    def add_button(self, path, name):
        img = PhotoImage(file=path)
        self.imgs.append(img)

        def click():
            self.set_mode(name)

        b = Button(self.panel, image=img, command=click)
        b.pack(side=LEFT, padx=3, pady=3)
        self.tips[b] = name
        b.bind("<Enter>", self.OnNotify)
        b.bind("<Leave>", self.hide_tip)

    def OnNotify(self, e):
        if e.widget in self.tips:
            text = self.tips[e.widget]
        else:
            return
        self.hide_tip(None)
        x = e.widget.winfo_rootx() - self.win.winfo_rootx() + 4
        y = e.widget.winfo_rooty() - self.win.winfo_rooty() + e.widget.winfo_height() + 2
        t = Label(self.win, text=text, bg="#fff8c4", relief=SOLID, bd=1)
        t.place(x=x, y=y)
        t.lift()
        self.tip = t

    def hide_tip(self, e):
        if self.tip != None:
            self.tip.destroy()
            self.tip = None

    def on_menu(self):
        for mode in self.checks:
            if mode == self.mode:
                self.checks[mode].set(1)
            else:
                self.checks[mode].set(0)

    def set_mode(self, mode):
        self.mode = mode
        self.on_menu()

    def redraw(self):
        self.c.delete("all")
        for index, shape in enumerate(self.figures):
            shape.Show(self.c, tags=f"figure{index}")
        self.show_selection()

    def show_selection(self):
        self.c.delete("selection")
        if self.selected is None:
            return
        bounds = self.c.bbox(f"figure{self.selected}")
        if bounds:
            x1, y1, x2, y2 = bounds
            self.c.create_rectangle(
                x1 - 4, y1 - 4, x2 + 4, y2 + 4,
                outline="#2359b1", dash=(6, 3), width=2, tags="selection"
            )

    def select_shape(self, index):
        self.selected = index
        self.show_selection()

    def delete_shape(self, index):
        if 0 <= index < len(self.figures):
            name = self.figures[index].name()
            del self.figures[index]
            self.selected = None
            self.redraw()
            self.update_table()
            self.status.config(text="Видалено " + name)

    def collect_rows(self):
        rows = []
        for s in self.figures:
            rows.append((s.name(), s.x1, s.y1, s.x2, s.y2))
        return rows

    def update_table(self):
        if self.table == None:
            return
        self.table.set_rows(self.collect_rows(), self.selected)

    def on_table_close(self):
        self.table = None
        self.select_shape(None)

    def toggle_table(self):
        if self.table != None:
            self.table.close()
            return
        self.table = MyTable(self.win, self.on_table_close, self.select_shape, self.delete_shape)
        self.update_table()

    def read_csv(self, path):
        figures = []
        with open(path, encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f, delimiter=";", strict=True)
            for row in reader:
                if not row:
                    continue
                if len(row) != 5:
                    raise ValueError("У рядку має бути назва та чотири координати.")
                if len(figures) >= self.N:
                    raise ValueError(f"Можна відкрити не більше {self.N} фігур.")
                x1 = int(row[1])
                y1 = int(row[2])
                x2 = int(row[3])
                y2 = int(row[4])
                figures.append(self.create_shape(row[0], x1, y1, x2, y2))
        return figures

    def load_file(self):
        path = filedialog.askopenfilename(
            parent=self.win, filetypes=[("CSV", "*.csv")], title="Відкрити об'єкти"
        )
        if not path:
            return
        try:
            figures = self.read_csv(path)
        except (OSError, ValueError, csv.Error) as error:
            messagebox.showerror("Файл", f"Не вдалося відкрити об'єкти.\n{error}", parent=self.win)
            return
        self.figures = figures
        self.selected = None
        self.dragging = False
        self.redraw()
        self.update_table()
        self.status.config(text="Відкрито " + os.path.basename(path))

    def write_csv(self, path):
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerows(self.collect_rows())
        self.status.config(text="Збережено " + os.path.basename(path))

    def save_file(self):
        path = filedialog.asksaveasfilename(
            parent=self.win, defaultextension=".csv",
            filetypes=[("CSV", "*.csv")], title="Зберегти об'єкти"
        )
        if not path:
            return
        try:
            self.write_csv(path)
        except OSError as error:
            messagebox.showerror("Файл", f"Не вдалося зберегти об'єкти.\n{error}", parent=self.win)

    def trail(self, x, y):
        self.c.delete("temp")
        shape = self.make_shape(x, y)
        shape.Show(self.c, (4, 3), "temp")

    def make_shape(self, x, y):
        return self.create_shape(self.mode, self.startx, self.starty, x, y)

    def create_shape(self, name, x1, y1, x2, y2):
        for shape_type, _ in self.tools:
            if shape_type.label == name:
                shape = shape_type()
                shape.set(x1, y1, x2, y2)
                return shape
        raise ValueError(f"Невідома назва фігури: {name}")

    def on_down(self, e):
        self.startx = e.x
        self.starty = e.y
        self.dragging = True

    def on_move(self, e):
        if self.dragging == False:
            return
        self.trail(e.x, e.y)

    def on_up(self, e):
        if self.dragging == False:
            return
        self.dragging = False
        self.c.delete("temp")
        if len(self.figures) >= self.N:
            return
        self.figures.append(self.make_shape(e.x, e.y))
        self.redraw()
        self.update_table()

    def close_app(self):
        if self.table != None:
            self.table.close()
        self.win.destroy()

    def about(self):
        messagebox.showinfo("Довідка", "Lab5. Кузнецов Кирило, група IM-о51", parent=self.win)


# singleton Меєрса: об'єкт з'явиться при першому getInstance
obj = None


def getInstance():
    global obj
    if obj == None:
        obj = MyEditor()
    return obj
