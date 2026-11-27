<div style="line-height: 1.25; page-break-after: always;">
<div style="text-align: center; font-size: 24px; margin-top: 28px;">
<p style="margin: 0 0 10px;">Міністерство освіти і науки України</p>
<p style="margin: 0 0 10px;">Національний технічний університет України</p>
<p style="margin: 0 0 10px;">«Київський політехнічний інститут імені Ігоря Сікорського»</p>
<p style="margin: 0 0 10px;">Факультет інформатики та обчислювальної техніки</p>
<p style="margin: 0 0 10px;">Кафедра обчислювальної техніки</p>
</div>

<div style="text-align: center; margin-top: 56px;">

<h1 style="font-size: 22px;">Лабораторна робота №5</h1>

<h2 style="font-size: 22px;">з дисципліни «Об'єктно-орієнтоване програмування»</h2>

<h3 style="font-size: 22px; margin-top: 8px;">на тему</h3>

<h2 style="font-size: 22px;">«Розробка багатовіконного інтерфейсу користувача для графічного редактора об'єктів»</h2>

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

У списку я п'ятий (Ж = 5). Для непарного номера за завданням потрібен Singleton Меєрса. У мене редактор MyEditor створюється при першому виклику getInstance. Відтоді функція повертає той самий об'єкт.

У редакторі шість фігур з лаби 4. Прямокутник будую за двома кутами й зафарбовую жовтим. Для білого еліпса веду мишу від центру. Під час малювання всіх фігур видно чорний пунктир. На панелі для кожної фігури є своя іконка з підказкою. Каркас куба малюю без заливки. Під час введення видно пунктир, після відпускання миші лишаються суцільні ребра.

Через пункт «Таблиця» відкриваю окреме вікно MyTable зі стовпцями «Назва», x1, y1, x2, y2. Поки таблиця відкрита, можу далі малювати. Тим самим пунктом її закриваю. Після виходу з редактора закриваються обидва вікна. Коли справа є місце, таблиця відкривається поруч. На меншому екрані вікна стають поруч у меншому розмірі або одне під одним. Після закриття таблиці редактор повертається до попереднього розміру й місця.

Щоб записати фігури у CSV, у меню «Файл» обираю «Зберегти». На кожну фігуру йде один рядок з назвою та чотирма координатами. Між полями ставлю крапку з комою.

### Бонусні можливості

1. Коли вибираю рядок мишею, навколо відповідної фігури з'являється синя рамка.
2. Кнопка «Видалити» прибирає вибрану фігуру з полотна і з таблиці.
3. Через «Файл» → «Відкрити» завантажую збережений CSV. Фігури з файла з'являються на полотні, а їхні координати повертаються в таблицю.

Функції вибору й видалення передаю в MyTable під час створення вікна. Таблиця передає їм номер рядка. Роботу зі списком фігур виконує MyEditor.

---

## Вихідний текст програми

### Lab5.py

```python
from editor import getInstance
from point import PointShape
from line import LineShape
from rect import RectShape
from ellipse import EllipseShape
from line_circles import LineWithCircles
from cube import CubeWireframe


tools = [
    (PointShape, "point.gif"),
    (LineShape, "line.gif"),
    (RectShape, "rect.gif"),
    (EllipseShape, "ellipse.gif"),
    (LineWithCircles, "linecirc.gif"),
    (CubeWireframe, "cube.gif"),
]

if __name__ == "__main__":
    ed = getInstance()
    ed.run(tools)

# Запуск з кореня репозиторію: python labs/lab5/Lab5.py
```

### editor.py

```python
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
```

### table_win.py

```python
from tkinter import *
from tkinter import ttk


class MyTable:
    def __init__(self, parent, on_close, on_select, on_delete):
        self.parent = parent
        self.on_close = on_close
        self.on_select = on_select
        self.on_delete = on_delete
        self.editor_geometry = None
        self.editor_state = None
        self.top = Toplevel(parent)
        self.top.title("Таблиця")
        self.top.withdraw()

        cols = ("Назва", "x1", "y1", "x2", "y2")
        self.tree = ttk.Treeview(self.top, columns=cols, show="headings", selectmode="browse")
        for column in cols:
            self.tree.heading(column, text=column)
            self.tree.column(column, width=56, minwidth=45, anchor=CENTER)
        self.tree.column("Назва", width=150, minwidth=134, anchor=W)
        scroll = ttk.Scrollbar(self.top, orient=VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.delete_button = ttk.Button(
            self.top, text="Видалити", command=self.delete_selected, state=DISABLED
        )
        self.delete_button.pack(side=BOTTOM, anchor=E, padx=8, pady=4)
        scroll.pack(side=RIGHT, fill=Y)
        self.tree.pack(fill=BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.selection_changed)
        self.tree.bind("<Delete>", self.delete_selected)
        self.top.protocol("WM_DELETE_WINDOW", self.close)
        self.place_windows()
        self.top.deiconify()

    def place_windows(self):
        parent = self.parent
        parent.update_idletasks()
        screen_width = parent.winfo_screenwidth()
        screen_height = parent.winfo_screenheight()
        editor_width = parent.winfo_width()
        editor_height = parent.winfo_height()
        width = min(500, screen_width - 40)
        height = min(340, screen_height - 108)
        x = parent.winfo_rootx() + editor_width + 28
        y = max(20, min(parent.winfo_y(), screen_height - height - 90))

        if x + width + 20 > screen_width:
            self.editor_state = parent.state()
            if self.editor_state == "zoomed":
                parent.state("normal")
                parent.update_idletasks()
            self.editor_geometry = parent.geometry()

            if screen_width >= 960:
                width = min(500, max(410, screen_width // 3))
                editor_width = min(editor_width, screen_width - width - 72)
                editor_height = min(editor_height, screen_height - 108)
                x = editor_width + 44
                y = 22
            else:
                editor_width = min(editor_width, screen_width - 44)
                editor_height = min(editor_height, (screen_height - 160) * 2 // 3)
                x = 16
                y = editor_height + 90
                height = min(height, screen_height - y - 90)
            parent.geometry(f"{editor_width}x{editor_height}+16+22")

        self.top.geometry(f"{width}x{height}+{x}+{y}")

    def selected_row(self):
        selection = self.tree.selection()
        if selection:
            return int(selection[0])
        return None

    def selection_changed(self, event=None):
        index = self.selected_row()
        state = DISABLED if index is None else NORMAL
        self.delete_button.config(state=state)
        self.on_select(index)

    def delete_selected(self, event=None):
        index = self.selected_row()
        if index is not None:
            self.on_delete(index)
        return "break"

    def set_rows(self, rows, selected=None):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for index, row in enumerate(rows):
            self.tree.insert("", END, iid=str(index), values=row)
        if selected is not None:
            self.tree.selection_set(str(selected))
            self.tree.see(str(selected))
        self.selection_changed()

    def close(self):
        self.top.destroy()
        if self.editor_geometry is not None:
            self.parent.geometry(self.editor_geometry)
            self.parent.state(self.editor_state)
        self.on_close()
```

### shape.py

```python
from abc import ABC, abstractmethod


class Shape(ABC):
    label = "Фігура"

    def __init__(self):
        self.x1 = 0
        self.y1 = 0
        self.x2 = 0
        self.y2 = 0

    def set(self, x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def name(self):
        return self.label

    @abstractmethod
    def Show(self, c, dash="", tags=""):
        pass
```

### point.py

```python
from shape import Shape


class PointShape(Shape):
    label = "Крапка"

    def set(self, x1, y1, x2, y2):
        Shape.set(self, x2, y2, x2, y2)

    def Show(self, c, dash="", tags=""):
        r = 4
        fill = "black"
        if dash:
            fill = ""
        c.create_oval(
            self.x1 - r, self.y1 - r, self.x1 + r, self.y1 + r,
            outline="black", fill=fill, dash=dash, tags=tags
        )
```

### line.py

```python
from shape import Shape


class LineShape(Shape):
    label = "Лінія"

    def Show(self, c, dash="", tags=""):
        c.create_line(
            self.x1, self.y1, self.x2, self.y2,
            fill="black", width=2, dash=dash, tags=tags
        )
```

### rect.py

```python
from shape import Shape


class RectShape(Shape):
    label = "Прямокутник"

    def Show(self, c, dash="", tags="", fill="yellow"):
        if dash:
            fill = ""
        c.create_rectangle(
            self.x1, self.y1, self.x2, self.y2,
            outline="black", fill=fill, width=2, dash=dash, tags=tags
        )
```

### ellipse.py

```python
from shape import Shape


class EllipseShape(Shape):
    label = "Еліпс"

    def Show(self, c, dash="", tags=""):
        x1 = self.x1
        y1 = self.y1
        dx = abs(self.x2 - x1)
        dy = abs(self.y2 - y1)
        fill = "white"
        if dash:
            fill = ""
        c.create_oval(
            x1 - dx, y1 - dy, x1 + dx, y1 + dy,
            outline="black", fill=fill, width=2, dash=dash, tags=tags
        )
```

### line_circles.py

```python
from line import LineShape
from ellipse import EllipseShape


class LineWithCircles(LineShape, EllipseShape):
    label = "Лінія з кружечками"

    def Show(self, c, dash="", tags=""):
        x1 = self.x1
        y1 = self.y1
        x2 = self.x2
        y2 = self.y2
        LineShape.Show(self, c, dash, tags)
        r = 8
        try:
            self.set(x1, y1, x1 + r, y1 + r)
            EllipseShape.Show(self, c, dash, tags)
            self.set(x2, y2, x2 + r, y2 + r)
            EllipseShape.Show(self, c, dash, tags)
        finally:
            self.set(x1, y1, x2, y2)
```

### cube.py

```python
from line import LineShape
from rect import RectShape


class CubeWireframe(LineShape, RectShape):
    label = "Каркас куба"

    def Show(self, c, dash="", tags=""):
        x1 = self.x1
        y1 = self.y1
        x2 = self.x2
        y2 = self.y2
        RectShape.Show(self, c, dash, tags, fill="")
        dx = 36
        dy = -28
        try:
            self.set(x1 + dx, y1 + dy, x2 + dx, y2 + dy)
            RectShape.Show(self, c, dash, tags, fill="")
            corners = [(x1, y1), (x1, y2), (x2, y1), (x2, y2)]
            for x, y in corners:
                self.set(x, y, x + dx, y + dy)
                LineShape.Show(self, c, dash, tags)
        finally:
            self.set(x1, y1, x2, y2)
```

---

## Діаграми

### Діаграма класів

Стрілка успадкування веде до батьківського класу. Лінія з кружечками й каркас куба під час малювання викликають Show обох батьківських класів.

```
PointShape       ─────────→ Shape
LineShape        ─────────→ Shape
RectShape        ─────────→ Shape
EllipseShape     ─────────→ Shape

LineWithCircles  ─────────→ LineShape, EllipseShape
CubeWireframe    ─────────→ LineShape, RectShape

MyEditor (Singleton Меєрса, getInstance)
MyEditor         ─────────→ список Shape (0..106)
MyEditor         ─────────→ MyTable (0..1)
MyEditor ── set_rows(рядки) → MyTable
MyTable ── callback закриття → MyEditor
MyTable ── вибір / видалення за номером рядка → MyEditor
```

### Приклад файлу об'єктів

Ці рядки з objects.csv відповідають шести фігурам у таблиці на рисунку 2.

```csv
Крапка;66;75;66;75
Лінія;117;120;292;54
Прямокутник;349;70;557;180
Еліпс;178;263;283;329
Лінія з кружечками;61;414;301;460
Каркас куба;430;274;588;430
```

---

## Скріншоти

### Рис. 1. Головне вікно редактора та шість типів фігур

<img src="screenshots/main_window.png" style="width: 100%; max-width: 800px;">

_Рис. 1. Головне вікно редактора та шість типів фігур_

### Рис. 2. Вікно таблиці з назвами та координатами

<img src="screenshots/table_window.png" style="width: 100%; max-width: 800px;">

_Рис. 2. Вікно таблиці з назвами та координатами_

### Рис. 3. Вибір рядка та підсвітка куба в області 1024 × 768

<img src="screenshots/two_windows.png" style="width: 100%; max-width: 800px;">

_Рис. 3. Вибір рядка та підсвітка куба в області 1024 × 768_

### Рис. 4. Рядок стану редактора після запису objects.csv

<img src="screenshots/file_save.png" style="width: 100%; max-width: 800px;">

_Рис. 4. Рядок стану редактора після запису objects.csv_

### Рис. 5. Каркас куба видалено з полотна й таблиці

<img src="screenshots/bonus_deleted.png" style="width: 100%; max-width: 800px;">

_Рис. 5. Каркас куба видалено з полотна й таблиці_

### Рис. 6. Фігури й координати відновлено з CSV

<img src="screenshots/file_load.png" style="width: 100%; max-width: 800px;">

_Рис. 6. Фігури й координати відновлено з CSV_

---

## Висновки

Під час перевірки відкрив таблицю і домалював фігуру. Рядок з'явився одразу. Потім зберіг усі шість фігур у CSV і звірив координати з таблицею. Вибрав рядок куба, перевірив синю рамку й видалив його. Відкрив збережений файл і побачив, що куб і його рядок знову на місці.

Для нового інструмента треба написати Show у класі фігури й дописати клас та іконку до списку в Lab5.py.
