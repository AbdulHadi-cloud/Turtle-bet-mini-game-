cd from turtle import Turtle, Screen
from random import randint

screen = Screen()
screen.setup(width=830, height=800)

colours = ["red", "green", "blue", "yellow", "purple"]

user_input = screen.textinput("Place Bet!", "Choose a colour:")
if user_input is None:
    screen.exitonclick()
    exit()

user_input = user_input.lower()

# Finish line
finish_line = Turtle()
finish_line.hideturtle()
finish_line.penup()
finish_line.goto(370, 350)
finish_line.setheading(270)
finish_line.pendown()
finish_line.forward(700)

turtles = []
y_positions = [-200, -100, 0, 100, 200]

for i in range(5):
    turtle = Turtle(shape="turtle")
    turtle.color(colours[i])
    turtle.penup()
    turtle.goto(-370, y_positions[i])
    turtles.append(turtle)

is_on = True
finish_line_x = 370

while is_on:
    for turtle in turtles:
        turtle.forward(randint(10, 33))

        if turtle.xcor() >= finish_line_x:
            winner = turtle.pencolor()
            if winner == user_input:
                print("🎉 You win!!!")
            else:
                print(f"❌ You lose. The {winner} turtle won!")
            is_on = False
            break

screen.exitonclick()
