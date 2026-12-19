from guizero import App, Text

app = App(title="Sample App")
message = Text(app, text="Hellow")
next_message = Text(app, text="Wolrd")
app.display()
