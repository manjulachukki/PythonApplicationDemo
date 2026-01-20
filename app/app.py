from flask import Flask, render_template, request

def create_app():
    app = Flask(__name__)

    @app.route("/", methods=["GET", "POST"])
    def index():
        message = None
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            message = f"Hello, {name or 'World'}!"
        return render_template("index.html", message=message)

    @app.route("/healthz")
    def healthz():
        return {"status": "ok"}, 200

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)
