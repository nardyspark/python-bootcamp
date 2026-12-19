from guizero import App, Box, PushButton, Text, TextBox

CORRECT_PASSWORD = "pass"


def submit():
    if password_box.value==CORRECT_PASSWORD:
       result.value="acess granted"
       result.set_text_color(result, "green")
    else:
        result.value="incorrect"
        result.set_text_color(result, "red")

app = App(title="Password Checker", width=300, height=160)

Text(app, text="Enter your password")
password_box = TextBox(app, hide_text=True)

PushButton(app, text="Submit", command=submit)
# TODO: Add a Submit button that runs check_password
# TODO: Style the window with bg, color, font, and size
result = Text(app, text="")

app.display()
