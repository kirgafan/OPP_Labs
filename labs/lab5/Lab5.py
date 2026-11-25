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
