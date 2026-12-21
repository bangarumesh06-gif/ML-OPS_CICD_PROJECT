# This code is from ttps://github.com/bangarumesh06-gif/ML-OPS_CICD_PROJECT/edit/main/app.py



from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World"

if __name__ == "__main__":
    app.run(debug=True)
