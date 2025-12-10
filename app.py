from flask import Flask, render_template, send_file
import pandas as pd

app = Flask(__name__)

# Load data hasil clustering
df = pd.read_csv("cluster_results_final.csv")

@app.route("/")
def index():
    total_umkm = len(df)
    total_cluster = df["cluster"].nunique()
    noise = len(df[df["cluster"] == -1])

    return render_template(
        "index.html",
        tables=df.head(20).to_html(classes="table table-striped"),
        total_umkm=total_umkm,
        total_cluster=total_cluster,
        noise=noise
    )

@app.route("/download")
def download():
    return send_file("cluster_results_final.csv", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)


