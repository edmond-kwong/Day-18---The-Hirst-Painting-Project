import turtle
from turtle import Turtle, Screen
from random import choice

# from colorgram import extract, Color
#
# rgb_colors = []
# color_list = extract('image.jpg', 30)
# for color in color_list:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r,g,b)
#     rgb_colors.append(new_color)
#
# print(rgb_colors)

dot_per_side = 10
dot_diameter = 20
space_width = 50
corner_xy = int((dot_per_side/2 - 0.5) * (dot_diameter + space_width))

turtle.colormode(255)
color_list = [(206, 161, 87), (57, 89, 130), (143, 91, 42), (137, 27, 49), (221, 207, 109), (134, 175, 199), (154, 50, 84), (45, 56, 103), (166, 159, 43), (129, 187, 144), (82, 19, 42), (36, 43, 68), (185, 93, 105), (186, 141, 168), (86, 122, 178), (58, 40, 29), (80, 152, 163), (88, 156, 90), (193, 81, 73), (161, 201, 219), (79, 73, 42), (58, 127, 121), (45, 74, 77), (219, 175, 188), (170, 207, 164), (178, 188, 211)]

t = Turtle()
t.hideturtle()
t.speed("fastest")

def draw_circle(t_object, x, y, color_array, dot_size):
    selected_color = choice(color_array)
    t_object.penup()
    t_object.setpos(x,y)
    # t_object.pendown()
    t_object.dot(dot_size, selected_color)
    # t_object.color(selected_color, selected_color)
    # with t_object.fill():
    #     t_object.circle(int(dot_size/2))

for y_dot in range(dot_per_side):
    y_pos = -corner_xy + y_dot * (dot_diameter + space_width)
    for x_dot in range(dot_per_side):
        x_pos = -corner_xy + x_dot * (dot_diameter + space_width)
        draw_circle(t, x_pos, y_pos, color_list, dot_diameter)

s = Screen()
s.exitonclick()