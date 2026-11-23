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
