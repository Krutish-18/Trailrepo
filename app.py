from flask import Flask, render_template_string, request

app = Flask(__name__)

# Food Data
foods = [
    {"id": 1, "name": "Veg Biryani", "category": "Indian", "price": 180, "time": "30 mins"},
    {"id": 2, "name": "Chicken Burger", "category": "Fast Food", "price": 120, "time": "20 mins"},
    {"id": 3, "name": "Pizza", "category": "Italian", "price": 250, "time": "25 mins"},
    {"id": 4, "name": "Noodles", "category": "Chinese", "price": 150, "time": "20 mins"},
    {"id": 5, "name": "Dosa", "category": "South Indian", "price": 100, "time": "15 mins"},
]

# HTML Template
template = """
<!DOCTYPE html>
<html>
<head>
    <title>🍔 Food Delivery App</title>
    <style>
        body {
            font-family: Arial;
            margin: 0;
            background: linear-gradient(to right, #0f2027, #2c5364);
            color: white;
        }
        header {
            text-align: center;
            padding: 20px;
            font-size: 28px;
            font-weight: bold;
        }
        .delivery {
            text-align: center;
            margin: 10px;
            font-size: 20px;
            animation: move 5s linear infinite;
        }
        @keyframes move {
            0% { transform: translateX(-100%); }
            100% { transform: translateX(100%); }
        }
        .container {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
        }
        .card {
            background: white;
            color: black;
            margin: 15px;
            padding: 15px;
            border-radius: 10px;
            width: 250px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.3);
        }
        .btn {
            background: #007BFF;
            color: white;
            border: none;
            padding: 10px;
            width: 100%;
            border-radius: 5px;
            cursor: pointer;
        }
        .btn:hover {
            background: #0056b3;
        }
        input {
            width: 100%;
            padding: 8px;
            margin-top: 10px;
        }
        .summary {
            background: white;
            color: black;
            margin: 20px auto;
            padding: 20px;
            width: 300px;
            border-radius: 10px;
        }
    </style>
</head>
<body>

<header>🍔 Food Delivery App</header>

<div class="delivery">🚴 Delivery Boy is on the way...</div>

<div class="container">
    {% for food in foods %}
    <div class="card">
        <h3>{{ food.name }}</h3>
        <p><b>Category:</b> {{ food.category }}</p>
        <p><b>Price:</b> ₹{{ food.price }}</p>
        <p><b>Delivery Time:</b> {{ food.time }}</p>

        <form method="POST" action="/order">
            <input type="hidden" name="food_id" value="{{ food.id }}">
            <input type="number" name="qty" placeholder="Quantity" required>
            <button class="btn">Order Now</button>
        </form>
    </div>
    {% endfor %}
</div>

{% if order %}
<div class="summary">
    <h3>✅ Order Confirmed</h3>
    <p><b>Item:</b> {{ order.name }}</p>
    <p><b>Quantity:</b> {{ order.qty }}</p>
    <p><b>Total Price:</b> ₹{{ order.total }}</p>
    <p><b>Estimated Time:</b> {{ order.time }}</p>
</div>
{% endif %}

</body>
</html>
"""

@app.route("/", methods=["GET"])
def home():
    return render_template_string(template, foods=foods, order=None)

@app.route("/order", methods=["POST"])
def order():
    food_id = int(request.form["food_id"])
    qty = int(request.form["qty"])

    food = next((f for f in foods if f["id"] == food_id), None)

    if food:
        total = qty * food["price"]
        order_data = {
            "name": food["name"],
            "qty": qty,
            "total": total,
            "time": food["time"]
        }
        return render_template_string(template, foods=foods, order=order_data)

    return "Item not found", 404


# ✅ Fixed port for production access
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
