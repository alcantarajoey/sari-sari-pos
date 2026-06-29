"""
Sari-Sari Store POS System
Flask backend with JSON file persistence
Run: python app.py
Visit: http://localhost:5000
"""

from flask import Flask, jsonify, request, render_template
import json
import os
import random
import string
from datetime import datetime

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")

# ─────────────────────────────────────────────
#  Data helpers
# ─────────────────────────────────────────────

DEFAULT_DATA = {
    "storeName": "Sari-Sari Store",
    "categories": [
        {"id": 1, "name": "Snacks",        "emoji": "🍿"},
        {"id": 2, "name": "Drinks",        "emoji": "🥤"},
        {"id": 3, "name": "Canned Goods",  "emoji": "🥫"},
        {"id": 4, "name": "Condiments",    "emoji": "🫙"},
        {"id": 5, "name": "Personal Care", "emoji": "🧴"},
        {"id": 6, "name": "Household",     "emoji": "🏠"},
    ],
    "products": [
        {"id":  1, "name": "Nova",            "catId": 1, "price":  7,   "cost":  4,    "stock": 30, "low": 10, "emoji": "🍿", "sold": 0, "revenue": 0},
        {"id":  2, "name": "Chippy",          "catId": 1, "price":  7,   "cost":  4,    "stock": 25, "low": 10, "emoji": "🍟", "sold": 0, "revenue": 0},
        {"id":  3, "name": "Oishi",           "catId": 1, "price":  5,   "cost":  3,    "stock": 40, "low": 10, "emoji": "🟡", "sold": 0, "revenue": 0},
        {"id":  4, "name": "Skyflakes",       "catId": 1, "price": 10,   "cost":  6,    "stock": 20, "low": 10, "emoji": "🍘", "sold": 0, "revenue": 0},
        {"id":  5, "name": "Milo Sachet",     "catId": 2, "price":  8,   "cost":  5,    "stock": 50, "low": 10, "emoji": "☕", "sold": 0, "revenue": 0},
        {"id":  6, "name": "Kopiko 78",       "catId": 2, "price": 15,   "cost":  9,    "stock": 30, "low": 10, "emoji": "🧋", "sold": 0, "revenue": 0},
        {"id":  7, "name": "Royal 8oz",       "catId": 2, "price": 12,   "cost":  7,    "stock": 35, "low": 10, "emoji": "🥤", "sold": 0, "revenue": 0},
        {"id":  8, "name": "C2 Green Tea",    "catId": 2, "price": 25,   "cost": 15,    "stock": 20, "low": 10, "emoji": "🍵", "sold": 0, "revenue": 0},
        {"id":  9, "name": "Sardinas",        "catId": 3, "price": 20,   "cost": 12,    "stock": 18, "low":  5, "emoji": "🐟", "sold": 0, "revenue": 0},
        {"id": 10, "name": "Corned Beef",     "catId": 3, "price": 25,   "cost": 16,    "stock": 12, "low":  5, "emoji": "🥩", "sold": 0, "revenue": 0},
        {"id": 11, "name": "Tuyo",            "catId": 3, "price": 15,   "cost":  9,    "stock":  0, "low":  5, "emoji": "🐠", "sold": 0, "revenue": 0},
        {"id": 12, "name": "Toyo",            "catId": 4, "price": 10,   "cost":  6,    "stock": 15, "low":  5, "emoji": "🍶", "sold": 0, "revenue": 0},
        {"id": 13, "name": "Patis",           "catId": 4, "price": 10,   "cost":  6,    "stock": 12, "low":  5, "emoji": "🫙", "sold": 0, "revenue": 0},
        {"id": 14, "name": "Safeguard",       "catId": 5, "price": 45,   "cost": 30,    "stock":  8, "low":  5, "emoji": "🧼", "sold": 0, "revenue": 0},
        {"id": 15, "name": "Shampoo Sachet",  "catId": 5, "price":  6,   "cost":  3.5,  "stock": 30, "low": 10, "emoji": "🧴", "sold": 0, "revenue": 0},
        {"id": 16, "name": "Ariel Sachet",    "catId": 6, "price":  8,   "cost":  5,    "stock": 25, "low": 10, "emoji": "🫧", "sold": 0, "revenue": 0},
        {"id": 17, "name": "Candle",          "catId": 6, "price": 10,   "cost":  6,    "stock": 15, "low":  5, "emoji": "🕯️","sold": 0, "revenue": 0},
    ],
    "transactions": [],
    "nextProdId": 18,
    "nextCatId": 7,
    "totalTransactions": 0,
}


def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def gen_or():
    return "OR-" + "".join(random.choices(string.digits, k=4))


# ─────────────────────────────────────────────
#  Main page
# ─────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


# ─────────────────────────────────────────────
#  Categories API
# ─────────────────────────────────────────────

@app.route("/api/categories", methods=["GET"])
def get_categories():
    data = load_data()
    return jsonify(data["categories"])


@app.route("/api/categories", methods=["POST"])
def add_category():
    data = load_data()
    body = request.get_json()
    name  = (body.get("name") or "").strip()
    emoji = body.get("emoji") or "📦"
    if not name:
        return jsonify({"error": "Ilagay ang pangalan!"}), 400
    new_cat = {"id": data["nextCatId"], "name": name, "emoji": emoji}
    data["categories"].append(new_cat)
    data["nextCatId"] += 1
    save_data(data)
    return jsonify(new_cat), 201


@app.route("/api/categories/<int:cat_id>", methods=["PUT"])
def update_category(cat_id):
    data = load_data()
    cat = next((c for c in data["categories"] if c["id"] == cat_id), None)
    if not cat:
        return jsonify({"error": "Category not found"}), 404
    body = request.get_json()
    name  = (body.get("name") or "").strip()
    emoji = body.get("emoji") or cat["emoji"]
    if not name:
        return jsonify({"error": "Ilagay ang pangalan!"}), 400
    cat["name"]  = name
    cat["emoji"] = emoji
    save_data(data)
    return jsonify(cat)


@app.route("/api/categories/<int:cat_id>", methods=["DELETE"])
def delete_category(cat_id):
    data = load_data()
    cat = next((c for c in data["categories"] if c["id"] == cat_id), None)
    if not cat:
        return jsonify({"error": "Category not found"}), 404
    # cascade-delete products and remove them from transactions
    prod_ids = {p["id"] for p in data["products"] if p["catId"] == cat_id}
    data["products"] = [p for p in data["products"] if p["catId"] != cat_id]
    data["categories"] = [c for c in data["categories"] if c["id"] != cat_id]
    save_data(data)
    return jsonify({"deleted": cat_id, "products_removed": list(prod_ids)})


# ─────────────────────────────────────────────
#  Products API
# ─────────────────────────────────────────────

@app.route("/api/products", methods=["GET"])
def get_products():
    data = load_data()
    return jsonify(data["products"])


@app.route("/api/products", methods=["POST"])
def add_product():
    data = load_data()
    body = request.get_json()
    name  = (body.get("name") or "").strip()
    price = body.get("price")
    stock = body.get("stock")
    if not name or price is None or stock is None:
        return jsonify({"error": "Punan ang lahat ng fields!"}), 400
    new_prod = {
        "id":      data["nextProdId"],
        "name":    name,
        "catId":   int(body.get("catId", 0)),
        "price":   float(price),
        "cost":    float(body.get("cost") or 0),
        "stock":   int(stock),
        "low":     int(body.get("low") or 10),
        "emoji":   body.get("emoji") or "📦",
        "image":   body.get("image") or None,
        "sold":    0,
        "revenue": 0,
    }
    data["products"].append(new_prod)
    data["nextProdId"] += 1
    save_data(data)
    return jsonify(new_prod), 201


@app.route("/api/products/<int:prod_id>", methods=["PUT"])
def update_product(prod_id):
    data = load_data()
    prod = next((p for p in data["products"] if p["id"] == prod_id), None)
    if not prod:
        return jsonify({"error": "Product not found"}), 404
    body = request.get_json()
    name  = (body.get("name") or "").strip()
    price = body.get("price")
    stock = body.get("stock")
    if not name or price is None or stock is None:
        return jsonify({"error": "Punan ang lahat ng fields!"}), 400
    prod.update({
        "name":  name,
        "catId": int(body.get("catId", prod["catId"])),
        "price": float(price),
        "cost":  float(body.get("cost") or 0),
        "stock": int(stock),
        "low":   int(body.get("low") or 10),
        "emoji": body.get("emoji") or prod["emoji"],
        "image": body.get("image") if "image" in body else prod.get("image"),
    })
    save_data(data)
    return jsonify(prod)


@app.route("/api/products/<int:prod_id>", methods=["DELETE"])
def delete_product(prod_id):
    data = load_data()
    prod = next((p for p in data["products"] if p["id"] == prod_id), None)
    if not prod:
        return jsonify({"error": "Product not found"}), 404
    data["products"] = [p for p in data["products"] if p["id"] != prod_id]
    save_data(data)
    return jsonify({"deleted": prod_id})


# ─────────────────────────────────────────────
#  Checkout / Payment API
# ─────────────────────────────────────────────

@app.route("/api/checkout", methods=["POST"])
def checkout():
    data = load_data()
    body = request.get_json()
    cart  = body.get("cart", [])
    cash  = float(body.get("cash", 0))

    if not cart:
        return jsonify({"error": "Cart is empty"}), 400

    total = sum(item["price"] * item["qty"] for item in cart)
    if cash < total:
        return jsonify({"error": "Hindi sapat ang cash!"}), 400

    # Validate stock and deduct
    for item in cart:
        prod = next((p for p in data["products"] if p["id"] == item["id"]), None)
        if not prod:
            return jsonify({"error": f"Product {item['id']} not found"}), 404
        if prod["stock"] < item["qty"]:
            return jsonify({"error": f"Kulang na ang stock ng {prod['name']}!"}), 400

    receipt_items = []
    for item in cart:
        prod = next(p for p in data["products"] if p["id"] == item["id"])
        prod["stock"]   -= item["qty"]
        prod["sold"]    += item["qty"]
        prod["revenue"] += round(item["price"] * item["qty"], 2)
        receipt_items.append({
            "name":  item["name"],
            "emoji": item.get("emoji", "📦"),
            "qty":   item["qty"],
            "price": item["price"],
            "subtotal": round(item["price"] * item["qty"], 2),
        })

    data["totalTransactions"] += 1
    now = datetime.now()
    or_no = gen_or()
    transaction = {
        "id":       or_no,
        "date":     now.strftime("%b %d, %Y"),
        "time":     now.strftime("%I:%M %p"),
        "items":    receipt_items,
        "total":    round(total, 2),
        "cash":     cash,
        "change":   round(cash - total, 2),
    }
    data["transactions"].append(transaction)
    save_data(data)

    return jsonify({
        "success":   True,
        "receipt":   transaction,
        "totalTransactions": data["totalTransactions"],
    })


# ─────────────────────────────────────────────
#  Sales / Summary API
# ─────────────────────────────────────────────

@app.route("/api/sales", methods=["GET"])
def get_sales():
    data = load_data()
    products    = data["products"]
    categories  = data["categories"]
    total_rev   = round(sum(p["revenue"] for p in products), 2)
    total_cost  = round(sum(p["sold"] * p["cost"] for p in products), 2)
    total_profit = round(total_rev - total_cost, 2)
    total_sold  = sum(p["sold"] for p in products)

    rows = []
    for p in products:
        cat = next((c for c in categories if c["id"] == p["catId"]), None)
        revenue = round(p["revenue"], 2)
        cost_amt = round(p["sold"] * p["cost"], 2)
        rows.append({
            "id":       p["id"],
            "name":     p["name"],
            "emoji":    p["emoji"],
            "category": cat["name"] if cat else "-",
            "price":    p["price"],
            "cost":     p["cost"],
            "sold":     p["sold"],
            "revenue":  revenue,
            "totalCost": cost_amt,
            "profit":   round(revenue - cost_amt, 2),
            "stock":    p["stock"],
        })

    return jsonify({
        "summary": {
            "totalTransactions": data["totalTransactions"],
            "totalRevenue":  total_rev,
            "totalCost":     total_cost,
            "totalProfit":   total_profit,
            "totalUnitsSold": total_sold,
        },
        "rows": sorted(rows, key=lambda r: r["revenue"], reverse=True),
    })


# ─────────────────────────────────────────────
#  Store Name API
# ─────────────────────────────────────────────

@app.route("/api/store-name", methods=["GET"])
def get_store_name():
    data = load_data()
    return jsonify({"storeName": data.get("storeName", "Sari-Sari Store")})


@app.route("/api/store-name", methods=["PUT"])
def update_store_name():
    data = load_data()
    body = request.get_json()
    name = (body.get("storeName") or "").strip()
    if not name:
        return jsonify({"error": "Ilagay ang pangalan ng tindahan!"}), 400
    data["storeName"] = name
    save_data(data)
    return jsonify({"storeName": name})


# ─────────────────────────────────────────────
#  Run
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 50)
    print("  Sari-Sari Store POS  —  http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)
