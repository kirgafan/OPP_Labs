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
