import turtle

drawing_board = turtle.Screen()
drawing_board.bgcolor("green")
drawing_board.title("Turtle")

turtle_instance = turtle.Turtle()
num_sides = 6
angle = 360.0/ num_sides
side_length = 100
# ===============================
# KARE
# ===============================
"""
for i in range(4):
    turtle_instance.forward(200)
    turtle_instance.left(90)
"""
# ===============================
# YILDIZ
# ===============================
"""
for i in range(5):
    turtle_instance.right(144)
    turtle_instance.forward(150)
"""

# ===============================
# POLYGON
# ===============================
num_sides = 6
angle = 360.0/ num_sides
side_length = 100
for i in range(num_sides):
    turtle_instance.right(angle)
    turtle_instance.forward(side_length)
turtle.done()
