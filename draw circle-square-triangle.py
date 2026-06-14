from turtle import Turtle, Screen

window = Screen()

window.title("Welcome to the Turtle Demo!")
window.setup(width=800, height=400)
window.bgcolor("white") 
sam = Turtle()

lost_of_shapes = ["square", "triangle", "circle", "turtle"]




def draw_triangle():
    for _ in range(3):
        sam.pensize(3)
        sam.color("red")
        sam.shape("turtle")
        sam.forward(100)
        sam.left(120)
        
def draw_square():
    for _ in range(4):
        sam.pensize(5)
        sam.color("blue")
        sam.shape("circle")
        sam.forward(100)
        sam.left(90)

def draw_circle():
    sam.pensize(8)
    sam.color("green")
    sam.shape("square")
    sam.circle(50)


game_on = True
while game_on:
    user_input = window.textinput(title="Shape Selector", prompt="Which shape would you like to draw? (square, triangle, circle), write 'exit' to close" )
    if user_input in lost_of_shapes:
        if user_input == "square":
            draw_square()
        elif user_input == "triangle":
            draw_triangle()
        elif user_input == "circle":
            draw_circle()
    

    elif user_input == "exit":
        game_on = False
        window.clear()
        sam.color("black")
        sam.hideturtle()
        window.bgcolor("lightgray")
        sam.write("Thank you for using the Turtle Demo!", align="center", font=("Arial", 16, "normal"))


window.exitonclick()