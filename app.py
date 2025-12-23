import matplotlib
matplotlib.use("Agg")   # IMPORTANT: non-GUI backend

from flask import Flask, request, render_template
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    graph = None

    if request.method == "POST":
        dropvoltage = request.form.getlist("voltage")
        dropcurrent = request.form.getlist("current")

        dropvoltage = list(map(float, dropvoltage))
        dropcurrent = list(map(float, dropcurrent))

        # Plot graph
        plt.figure()
        plt.plot(dropvoltage, dropcurrent, marker='o')
        plt.xlabel("Drop Voltage (V)")
        plt.ylabel("Drop Current (mA)")
        plt.title("Drop Voltage vs Drop Current")
        plt.grid(True)

        # Save plot to memory
        img = io.BytesIO()
        plt.savefig(img, format="png", bbox_inches="tight")
        plt.close()
        img.seek(0)

        graph = base64.b64encode(img.getvalue()).decode()

    return render_template("index.html", graph=graph)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
