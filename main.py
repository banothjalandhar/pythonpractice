import turtle
import colorsys

# Screen setup
wn = turtle.Screen()
wn.bgcolor("black")
wn.title("Spiral Shell Pattern")

# Turtle setup
t = turtle.Turtle()
t.speed(0)
turtle.colormode(255)
t.width(2)
t.hideturtle()


def draw_spiral_shell():
    n = 100
    for i in range(n):
        hue = i / n
        col = colorsys.hsv_to_rgb(hue, 1, 1)
        r = int(col[0] * 255)
        g = int(col[1] * 255)
        b = int(col[2] * 255)
        t.pencolor(r, g, b)

        t.forward(i * 2)
        t.right(45)

    t.hideturtle()


draw_spiral_shell()
wn.mainloop()

l={1,2,3,1,2}
l.append((8))
print(l)
print(type(l))