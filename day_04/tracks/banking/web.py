from flask import Flask, render_template
from desktop import create_sample_bank

app = Flask(__name__)
bank = create_sample_bank()




@app.get("/")
def home():
    return render_template("index.html")

@app.get("/accounts")
def list_accounts():
    return render_template("list.html", accounts=bank.items)


@app.get("/accounts/<number>")
def detail_account(number):
    acc = bank.find(number)
    return render_template("details.html", account=acc)


if __name__ == "__main__":
    app.run(debug=True)
