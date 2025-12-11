import turtle
# Create a turtle object
pen = turtle.Turtle()
# Function to draw the curve of the heart
def curve():
   for _ in range(200):
       pen.right(1)
       pen.forward(1)
# Function to draw the full heart
def draw_heart():
   pen.fillcolor('red') # Set fill color
   pen.begin_fill()
   pen.left(140)
   pen.forward(113)
   curve()
   pen.left(120)
   curve()
   pen.forward(113)
   pen.end_fill()
# Function to add text inside the heart
def add_text():
   pen.up()
   pen.setpos(-50, 95) # Position for text
   pen.down()
   pen.color('white')
   pen.write("Love", font=("Verdana", 16, "bold"))
# Draw the heart and add text
draw_heart()
add_text()
# Hide the turtle and display the result
pen.hideturtle()
turtle.done()