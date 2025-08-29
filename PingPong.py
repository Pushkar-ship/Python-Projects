import turtle

wn = turtle.Screen()
wn.bgcolor("black")
wn.setup(width=800, height=600)
wn.title("Ping Pong")
wn.tracer(0)

# paddle A
paddle_a = turtle.Turtle()
paddle_a.speed(0)
paddle_a.shape("square")
paddle_a.color("white")
paddle_a.shapesize(stretch_wid=4, stretch_len=0.8)
paddle_a.penup()
paddle_a.goto(-350, 0)

# paddle B
paddle_b = turtle.Turtle()
paddle_b.speed(0)
paddle_b.shape("square")
paddle_b.color("white")
paddle_b.shapesize(stretch_wid=4, stretch_len=0.8)
paddle_b.penup()
paddle_b.goto(350, 0)

# Ball
ping_ball = turtle.Turtle()
ping_ball.speed(0)
ping_ball.shape("square")
ping_ball.color("white")
#paddle_b.shapesize(stretch_wid=4, stretch_len=0.8)
ping_ball.penup()
ping_ball.goto(0, 0)

ping_ball.dx= 0.17
ping_ball.dy = 0.17

#Pen
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Player A : 0  Player B : 0", align="center", font=("Courier", 24, "bold"))

# Score
score_a = 0
score_b = 0

# Movement functions
def paddle_a_up():
    y = paddle_a.ycor()
    if y < 250:
        y += 20
        paddless_a.sety(y)

def paddle_a_down():
    y = paddle_a.ycor()
    if y > -250:
        y -= 20
        paddle_a.sety(y)

def paddle_b_up():
    y = paddle_b.ycor()
    if y < 250:
        y += 20
        paddle_b.sety(y)

def paddle_b_down():
    y = paddle_b.ycor()
    if y > -250:
        y -= 20
        paddle_b.sety(y)

# Keys
wn.listen()
wn.onkey(paddle_a_up, "w")
wn.onkey(paddle_a_down, "s")
wn.onkey(paddle_b_up,"Up")
wn.onkey(paddle_b_down,"Down")


#main loop
while True:
    wn.update()

    # Ball movement
    ping_ball.setx(ping_ball.xcor() + ping_ball.dx)
    ping_ball.sety(ping_ball.ycor() + ping_ball.dy)

    # Border checking
    if ping_ball.ycor() > 290:
        ping_ball.sety(290)
        ping_ball.dy *= -1

    if ping_ball.ycor() < -290:
        ping_ball.sety(-290)
        ping_ball.dy *= -1

    if ping_ball.xcor() > 390:
        ping_ball.goto(0,0 )
        ping_ball.dx *= -1
        score_a += 1
        pen.clear()
        pen.write(f"Player A : {score_a}  Player B : {score_b}", align="center", font=("Courier", 24, "bold"))

    if ping_ball.xcor() < -390:
        ping_ball.goto(0,0)
        ping_ball.dx *= -1
        score_b += 1
        pen.clear()
        pen.write(f"Player A : {score_a}  Player B : {score_b}", align="center", font=("Courier", 24, "bold"))

    # Paddle collision

    if (340 < ping_ball.xcor() < 350) and (paddle_b.ycor() - 50 < ping_ball.ycor() < paddle_b.ycor() + 50):
        ping_ball.setx(340)
        ping_ball.dx *= -1

    if (-350 < ping_ball.xcor() < -340) and (paddle_a.ycor() - 50 < ping_ball.ycor() < paddle_a.ycor() + 50):
        ping_ball.setx(-340)
        ping_ball.dx *= -1