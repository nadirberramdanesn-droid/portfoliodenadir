from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/evenements")
def evenements():
    return render_template("evenements.html")

@app.route("/resultats")
def resultats():
    return render_template("resultats.html")

@app.route("/infos")
def infos():
    return render_template("infos.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True , port=5002)