from turtle import Turtle as T, Screen as S

screen = S()
timmy =T()


screen.listen()

def movew():
    timmy.forward(10)

screen.onkey(key="w", fun=movew )


def moves():
    timmy.backward(10)

screen.onkey(key="s", fun=moves )



def movea():
    timmy.left(10)

screen.onkey(key="a", fun=movea )



def moved():
    timmy.right(10)

screen.onkey(key="d", fun=moved )

def clear():
    timmy.home()
    timmy.clear()




screen.onkey(key="c", fun=clear )



screen.exitonclick()