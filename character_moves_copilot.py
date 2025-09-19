from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
boy = load_image('character.png')


def move_top():
    for x in range(0, 780, 20):
        draw_drawing(x, 560)


def move_bottom():
    for x in range(0, 760, 20):
        draw_drawing(780 - x, 90)


def move_left():
    for y in range(90, 560, 20):
        draw_drawing(20, y)


def move_right():
    for y in range(0, 470, 20):
        draw_drawing(780, 560 - y)


def move_rectangle():
    """캐릭터가 사각형 모양으로 이동"""
    move_top()
    move_right()
    move_bottom()
    move_left()


def move_triangle_side1():
    """삼각형의 첫 번째 변 (아래쪽 수평선)"""
    for x in range(200, 600, 20):
        draw_drawing(x, 90)


def move_triangle_side2():
    """삼각형의 두 번째 변 (오른쪽 대각선)"""
    for y in range(0, 200, 20):
        draw_drawing(600 - y, 90 + (y * 1.5))


def move_triangle_side3():
    """삼각형의 세 번째 변 (왼쪽 대각선)"""
    for y in range(0, 200, 20):
        draw_drawing(400 - y, 380 - (y * 1.5))


def move_triangle():
    """캐릭터가 삼각형 모양으로 이동"""
    move_triangle_side1()
    move_triangle_side2()
    move_triangle_side3()


def move_circle():
    """캐릭터가 원 모양으로 이동"""
    r = 200
    for i in range(270, 630, 20):
        x = r * math.cos(math.radians(i)) + 400
        y = r * math.sin(math.radians(i)) + 290
        draw_drawing(x, y)


def draw_drawing(x: float, y: float):
    """캐릭터와 배경을 그리는 함수"""
    clear_canvas_now()
    grass.draw_now(400, 30)
    boy.draw_now(x, y)
    delay(0.1)


# 메인 실행 루프
while True:
    move_rectangle()  # 사각 운동
    move_triangle()   # 삼각 운동
    move_circle()     # 원 운동


close_canvas()
