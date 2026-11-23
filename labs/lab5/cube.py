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
