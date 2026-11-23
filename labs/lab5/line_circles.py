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
