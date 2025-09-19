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
        draw_drawing(780, 560 - y +90)
    pass


def move_rectangle():
    move_top()
    move_right()
    move_bottom()
    move_left()
    pass

def move_triangle():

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
    move_rectangle()
    move_triangle()
    move_circle()
    break



close_canvas()
