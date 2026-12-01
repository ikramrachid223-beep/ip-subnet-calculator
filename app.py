from flask import Flask, render_template, request
from calculator import calculate_subnet

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None

    if request.method == "POST":
        ip_input = request.form.get("ip_address")

        try:
            result = calculate_subnet(ip_input)
        except ValueError:
            error = "Invalid IP address or CIDR notation!"

    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)