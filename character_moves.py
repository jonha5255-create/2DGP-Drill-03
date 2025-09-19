from pico2d import *

open_canvas()

grass = load_image('grass.png')
boy= load_image('character.png')

def move_ractangle():

    pass

def move_triangle():

    pass

def move_circle():
    clear_canvas_now()
    grass.draw_now(400,30)
    boy.draw_now(400,90)
    delay(0.1)

    pass


# fill here
while True:
   move_ractangle()
   move_triangle()
   move_circle()



close_canvas()
