from app import app
from flask import render_template
import random

foods = [

    "Pizza",
    "Burger",
    "Pilau",
    "Ugali and Beef",
    "Fish and Chips",
    "Chapati and Beans",
    "Chicken and Chips",
    "Rice and Chicken",
    "Mukimo",
    "Spaghetti"

]

@app.route("/")
def home():

    meal = random.choice(foods)

    return render_template(
        "index.html",
        meal=meal
    )