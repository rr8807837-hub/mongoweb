from flask import Flask, render_template, request
from pymongo import MongoClient
import os

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb+srv://rr8807837_db_user:raja44raja@cluster0.jstxelp.mongodb.net/")
db = client["mongoweb"]
collection = db["names"]

@app.route("/")
def index():
    return render_template("mongoweb.html", msg="")

@app.route("/save", methods=["POST"])
def save():
    text = request.form.get("text")
    color = request.form.get("color")
    gender= request.form.get("gender")
    if text:
        collection.insert_one({"name": text, "color": color ,"gender": gender})
        message = "Saved successfully!"
    else:
        message = "Please enter a name, color, and gender"

    return render_template("mongoweb.html", msg=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))