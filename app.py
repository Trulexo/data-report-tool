from flask import Flask, render_template, request
import pandas as pd
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/report", methods=["POST"])
def report():
    file = request.files["file"]
    action = request.form["action"]

    df = pd.read_csv(file)
    before = len(df)
    df = df.drop_duplicates()
    df = df.dropna(how='all')
    after = len(df)
    rows_removed = before - after
    rows = len(df)
    cols = len(df.columns)
    columns = ', '.join(df.columns.tolist())
    stats = df.describe().round(2).to_string()

    return render_template("result.html",
        action=action,
        rows=rows,
        cols=cols,
        columns=columns,
        rows_removed=rows_removed,
        stats=stats
    )

if __name__ == "__main__":
    app.run(debug=True)