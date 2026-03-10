from flask import Flask, render_template, request
from debate_graph import run_debate

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/debate", methods=["POST"])
def debate():

    topic = request.form["topic"]

    result = run_debate(topic)

    return render_template(
        "result.html",
        topic=topic,
        pro1=result["pro_round1"],
        con1=result["con_round1"],
        pro2=result["pro_round2"],
        con2=result["con_round2"],
        pro3=result["pro_round3"],
        con3=result["con_round3"],
        judge=result["judgement"]
    )


if __name__ == "__main__":
    app.run(debug=True)