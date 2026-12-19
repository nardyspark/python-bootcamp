from guizero import App, PushButton, Text


def increment():
    count.value = int(count.value) + 1
def decrement():
    count.value = int(count.value) - 1


# TODO: Add decrement(). Never go below 0



app = App(title="Minus", width=200, height=150)

count = Text(app, text="0", size=32)
PushButton(app, text="+", command=increment)
PushButton(app, text="-", command=decrement)
# TODO: Add a "-" button that runs decrement
# TODO: Style the window with bg, color, font, and size

app.display()
