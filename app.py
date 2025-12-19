from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load data hasil model
df = pd.read_csv("data/recommendations.csv")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    user_id = request.form["user_id"]

    df["user_id"] = df["user_id"].astype(str)

    data = (
        df[df["user_id"] == user_id]
        .dropna(subset=["Book-Title", "Book-Author"])
        .sort_values("prediction_score", ascending=False)
        .head(10)
    )

    return render_template(
        "result.html",
        data=data,
        user_id=user_id
    )

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=False)
