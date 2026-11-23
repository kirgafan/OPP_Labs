from shape import Shape


class LineShape(Shape):
    label = "Лінія"

    def Show(self, c, dash="", tags=""):
        c.create_line(
            self.x1, self.y1, self.x2, self.y2,
            fill="black", width=2, dash=dash, tags=tags
        )
