from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def attack():
    return render_template("attack.html")

if __name__ == "__main__":
    app.run(port=5000, debug=True)
