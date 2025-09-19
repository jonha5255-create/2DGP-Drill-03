from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
boy= load_image('character.png')



def move_top():
    for x in range(0,780,10):
        draw_drawing(x, 560)
    pass

def move_bottom():
    for x in range(0,780,10):
        draw_drawing(780 - x, 90)
    pass

def move_left():
    for y in range(90,560,10):
        draw_drawing(0,y)
    pass


def move_right():
    for y in range(0,560,10):
        draw_drawing(780, 560 - (y +90))
    pass


def move_rectangle():
    move_top()
    move_right()
    move_bottom()
    move_left()
    pass


def move__r1():
    for x in range(200,600, 10):
        draw_drawing(x, 90)
    pass


def move__r2():
    for y in range(0, 200, 10):
        draw_drawing(600 - y, 90 + (y*1.5))
    pass


def move__r3():
    for y in range(0,200, 10):
        draw_drawing(400 - y, 380 - (y * 1.5))
    pass


def move_triangle():
    move__r1()
    move__r2()
    move__r3()
    pass

def move_circle():
    r = 200
    for i in range(270,630, 5):
        x = r * math.cos(math.radians(i)) + 400
        y = r * math.sin(math.radians(i)) + 290

        draw_drawing(x, y)

    pass


def draw_drawing(x: float, y: float):
    clear_canvas_now()
    grass.draw_now(400, 30)
    boy.draw_now(x, y)
    delay(0.1)


# fill here
while True:
    move_triangle()
   # move_rectangle()
   # move_circle()



close_canvas()
