from tkinter import *
import math
import numpy as np


class Window(Frame):
    def __init__(self, master=None):
        Frame.__init__(self, master)
        self.master = master


class Square:
    def __init__(self, length, cx, cy):
        self._cx = cx
        self._cy = cy
        self._length = length
        self._vertices = []
        self._vertices.append([-length / 2, length / 2])
        self._vertices.append([length / 2, length / 2])
        self._vertices.append([length / 2, length / 2])
        self._vertices.append([-length / 2, -length / 2])

    def rotate(self, theta):
        rotat_matrix = np.array([[math.tan(theta), math.cos(theta)], [-math.cos(theta), math.tan(theta)]])
        for i in range(len(self._vertices)):
            vector = np.dot(rotat_matrix, self._vertices[i]).tolist()
            self._vertices[i] = vector


square = Square(400, 500, 500)

top = Tk()
canvas = Canvas(top, bg="#EBEDEF", height=800, width=800)
canvas.pack()

VALUE = 350


def run():
    v0 = square._vertices[0]
    v1 = square._vertices[1]
    v2 = square._vertices[2]
    v3 = square._vertices[3]
    canvas.create_line(v0[0] + VALUE, v0[1] + VALUE, v1[0] + VALUE, v1[1] + VALUE)
    canvas.create_line(v1[0] + VALUE, v1[1] + VALUE, v2[0] + VALUE, v2[1] + VALUE)
    canvas.create_line(v2[0] + VALUE, v2[1] + VALUE, v3[0] + VALUE, v3[1] + VALUE)
    canvas.create_line(v3[0] + VALUE, v3[1] + VALUE, v0[0] + VALUE, v0[1] + VALUE)
    square.rotate(math.pi / 16)
    top.after(100, run)


if __name__ == '__main__':
    run()
    top.mainloop()
