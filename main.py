import turtle
import pandas as pd
screen = turtle.Screen()
screen.title('INDIA State Game')
# screen.setup(width=800, height=600)

image = "D:\python_projects\indiaState_game\political-map.gif"
turtle.addshape(image)

turtle.shape(image)
data = pd.read_csv("D:\python_projects\states_data.csv")

# def get_mouse_click_coor(x, y):
#     print(x, y)

# turtle.onscreenclick(get_mouse_click_coor)
# turtle.mainloop()

writer = turtle.Turtle()
writer.hideturtle()
writer.penup()

guessed_states = []
game_is_on = True
while game_is_on:
    answer_state = screen.textinput(title= "Guess the state", prompt="what's the state name:")
    print(answer_state)
    state_data = data[data['state'].str.title() == 'answer_state'] 
    
    if answer_state is None:
        game_is_on = False

    answer_state = answer_state.title()

    # Exit condition
    if answer_state == "Exit":
        game_is_on = False 

    # Check if state exists
    state_data = data[data["state"] == answer_state]

    # Avoid duplicates
    if not state_data.empty and answer_state not in guessed_states:
        guessed_states.append(answer_state)

        x = int(state_data["x"].iloc[0])
        y = int(state_data["y"].iloc[0])

        writer.goto(x, y)
        writer.write(answer_state, align="center", font=("Arial", 10, "normal"))

screen.exitonclick()