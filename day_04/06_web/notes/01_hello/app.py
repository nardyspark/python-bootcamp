from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    return "Welcom to my site!"

@app.get("/about/")
def about():
    return "I'm handsome"

@app.get("/hello/<name>")
def hello(name):
    return f"I'm handsome, {name}"


if __name__ == "__main__":
    app.run(debug=True)
