
from flask import Flask, request

app = Flask(__name__)
FILE_PATH = "data/message.txt"

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        message = request.form.get("message", "")

        with open(FILE_PATH, "w") as file:
            file.write(message)

    try:
        with open(FILE_PATH, "r") as file:
            message = file.read()
    except FileNotFoundError:
        message = "No message saved yet."

    return f"""
        <h1>Simple Message App</h1>
        <p>Saved message: {message}</p>

        <form method="POST">
            <input type="text" name="message"
                   placeholder="Enter a message">
            <button type="submit">Save</button>
        </form>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
