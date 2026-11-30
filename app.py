from flask import Flask, render_template

# Create our Flask application
app = Flask(__name__)

# Our first birthday website route
@app.route("/")
def home():
    return render_template("index.html")

# Start the website
if __name__ == "__main__":
    app.run(debug=True)