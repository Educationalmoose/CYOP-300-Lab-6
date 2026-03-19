"""
Name: Mason Conaway
Date: 3/18/2026
Course: CYOP 300
"""

from flask import Flask
from flask import render_template
# from flask import request

app = Flask(__name__)

drink_types = [
    {
        "type": "Coffee",
        "image": ""
    },
    {
        "type": "Milk Tea",
        "image": ""
    },
    {
        "type": "Fruit Tea",
        "image": ""
    },
    {
        "type": "Lemonade",
        "image": ""
    }
]

store_locations = [
    {
        "name": "Downtown Frederick",
        "address": "10 S Market St, Frederick, MD",
        "image": "downtown-frederick.png",
        "link": "https://maps.app.goo.gl/RnADwWN3cSZkWLRv5"
    },
    {
        "name": "H-Mart Frederick",
        "address": "1063 W Patrick St, Frederick, MD",
        "image": "hmart-frederick.png",
        "link": "https://maps.app.goo.gl/EPyPZ242pnA2g4Jr9"
    },
    {
        "name": "H-Mart Ellicott City",
        "address": "3301 N Ridge Rd, Ellicott City, MD",
        "image": "hmart-ellicott-city.png",
        "link": "https://maps.app.goo.gl/g5RycCeB7tfe7Dc2A"
    }
]

top_ten_boba_drinks = [
    {
        "number": "1",
        "name": "Mad Mango Slush",
        "description": "Mango fruit slush with mango popping boba and mango jelly",
        "image": "",
    },
    {
        "number": "2",
        "name": "Matcha Seafoam Tea",
        "description": "Matcha milk tea with boba and seasalt cream",
        "image": "",
    },
    {
        "number": "3",
        "name": "Camo Thai Tea",
        "description": "Thai milk tea with boba and seasalt cream",
        "image": "",
    },
    {
        "number": "4",
        "name": "Black Milk Tea",
        "description": "Black milk tea with double boba",
        "image": "",
    },
    {
        "number": "5",
        "name": "Pink Lemonade",
        "description": "Strawberry lemonade with strawberry and kiwi popping boba",
        "image": "",
    },
    {
        "number": "6",
        "name": "Coconut Almond Milk Tea",
        "description": "Coconut milk tea made with almond milk and rainbow coconut jelly",
        "image": "",
    },
    {
        "number": "7",
        "name": "Taro QQ",
        "description": "Taro milk tea with boba and lychee jelly",
        "image": "",
    },
    {
        "number": "8",
        "name": "Cookies and Cream Slush",
        "description": "Cookies and cream slush with oreo crumble and chocolate syrup",
        "image": "",
    },
    {
        "number": "9",
        "name": "Dirty Chai",
        "description": "Chai milk tea with a shot of espresso and boba",
        "image": "",
    },
    {
        "number": "10",
        "name": "Brown Sugar Oat",
        "description": "Brown sugar milk tea made with oat milk and boba with brown sugar syrup",
        "image": "",
    }
]

@app.route('/')
def home():
    """Home directory for the website"""
    return render_template('juno_homepage.html', locations=store_locations)

@app.route('/signin/')
def sign_in():
    """Sign in page"""
    return render_template('juno_sign_in.html')

@app.route('/toptenboba/')
def top_ten_boba():
    """Screen that shows the top 10 boba"""
    return render_template("juno_top_ten_boba.html", topten=top_ten_boba_drinks)

if __name__ == '__main__':
    app.run(debug=True)
