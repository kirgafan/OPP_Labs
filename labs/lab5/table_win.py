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
