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
