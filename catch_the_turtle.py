import turtle
import random

screen = turtle.Screen()
screen.bgcolor("light blue")
screen.title("Catch The Purple")
FONT = ('Arial', 20, 'normal')
grid_size = 10
score = 0
game_over = False

#turtle list
turtle_list = []

#score turtle
score_turtle = turtle.Turtle()

#countdown turtle
countdown_turtle = turtle.Turtle()

def setup_score_turtle():
    score_turtle.hideturtle()
    score_turtle.color("dark blue")
    score_turtle.penup()

    top_height = screen.window_height() / 2
    y = top_height * 0.9
    score_turtle.setpos(0,y)
    score_turtle.write("Score: 0",move=False,align="center",font=FONT)

def make_turtle(x,y):
    t = turtle.Turtle()

    def handle_click(x,y):
        global score
        score += 1
        score_turtle.clear()
        score_turtle.write("Score: {}".format(score), move=False, align="center", font=FONT)
    t.onclick(handle_click)
    t.penup()
    t.shape("turtle")
    t.color("green")
    t.shapesize(2,2)
    t.goto(x * grid_size,y * grid_size)
    turtle_list.append(t)

x_coordinates = [-20,-10,0,10,20]
y_coordinates = [20,10,0,-10]

def setup_turtle():
    for x in x_coordinates:
        for y in y_coordinates:
            make_turtle(x,y)

def hide_turtle():
    for t in turtle_list:
        t.hideturtle()

#recursive function
def show_turtles_random():
    if not game_over:
        hide_turtle()
        random.choice(turtle_list).showturtle()
        screen.ontimer(show_turtles_random,500)


def countdown(time):
    global game_over
    countdown_turtle.hideturtle()
    countdown_turtle.color("black")
    countdown_turtle.penup()
    top_height = screen.window_height() / 2
    y = top_height * 0.9
    countdown_turtle.setpos(0, y-30)
    countdown_turtle.clear()

    if time > 0:
        countdown_turtle.clear()
        countdown_turtle.write("Time: {}".format(time), move=False, align="center", font=FONT)
        screen.ontimer(lambda : countdown(time-1),1000) #doğru kullanım lambdalı, olmasa da çalışırdı ama













    else:
        game_over = True
        countdown_turtle.clear()
        hide_turtle()
        countdown_turtle.write("GAME OVER", move=False, align="center", font=FONT)
def start_game_over():
    turtle.tracer(0)
    setup_score_turtle()
    setup_turtle()
    hide_turtle()
    show_turtles_random()
    countdown(30)
    turtle.tracer(1)
"""
tracer(0) ile ekran güncellemeleri kapatılır.

Tüm hazırlıklar (turtle'ların yerleştirilmesi, skor vs.) hızlıca yapılır, ama ekrana çizilmez.

Hazırlık bitince tracer(1) ile tekrar güncellemeler açılır ve tüm değişiklikler bir anda ekrana yansır.
"""

start_game_over()
turtle.mainloop()