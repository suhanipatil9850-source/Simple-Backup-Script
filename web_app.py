from flask import Flask, render_template, request

from i import create_backup

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    success = None
    message = ""
    backup_path = ""

    if request.method == "POST":
        source = request.form.get("source", "").strip()
        destination = request.form.get("destination", "").strip()

        success, message, backup_path = create_backup(source, destination)

    return render_template(
        "index.html",
        success=success,
        message=message,
        backup_path=backup_path,
    )


if __name__ == "__main__":
    app.run(debug=True)
