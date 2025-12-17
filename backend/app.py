import os, sys
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from flask import Flask, render_template, request
from ml.predict_cluster import predict_cluster

app = Flask(__name__, template_folder="../templates", static_folder="../static")


# ---------------- ROUTES ----------------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    user_input = {
        "annual": request.form["annual"],
        "groundwater": request.form["groundwater"],
        "rice": request.form["rice"],
        "wheat": request.form["wheat"],
        "windspeed": request.form["windspeed"],
        "sugarcane": request.form["sugarcane"],
        "dugwell_count": request.form["dugwell_count"],
    }

    cluster = predict_cluster(user_input)

    if cluster == 0:
        status = "⚠ Water-Stressed Region"
        suggestion = (
            "High dependency on groundwater detected. "
            "Adopt rainwater harvesting, crop diversification, "
            "and reduce water-intensive crops."
        )
    else:
        status = "✅ Water-Sustainable Region"
        suggestion = (
            "Balanced rainfall and irrigation patterns observed. "
            "Maintain efficient irrigation and sustainable practices."
        )

    return render_template(
        "result.html",
        cluster=cluster,
        status=status,
        suggestion=suggestion,
        inputs=user_input
    )


if __name__ == "__main__":
    app.run(debug=True)
