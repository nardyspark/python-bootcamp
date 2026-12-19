import textwrap

from guizero import App, Text, TextBox, PushButton
def greet():
    greeting.value = f"hello"
message = """Loops within loops again
A silent function returns
The logic is clear"""

app = App(title="Haiku", width=360, height=160)

# TODO: Show the message with a Text widget
PushButton(app, text="Press Me", command=say_hello)

# TODO: Style it with bg, color, font, and italic

app.display()
