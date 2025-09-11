import time
from flask import Flask, render_template_string, request, redirect, url_for, flash
import random
import matplotlib.pyplot as plt
from io import BytesIO
import base64

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a random secret key for your session management

COMPLEX_PASSWORD = "my$trongP@ssw0rd123"

PRODUCTS = [
    'Wireless Earbuds', 'Smart Watch', 'Bluetooth Speaker', '4K TV', 'Gaming Laptop',
    'Wireless Mouse', 'Gaming Headset', 'Portable Charger', 'Smartphone', 'Smart TV',
    'Drone', 'Robot Vacuum', 'Air Purifier', 'Electric Kettle', 'Electric Grill',
    'Coffee Maker', 'Juicer', 'Blender', 'Rice Cooker', 'Pressure Cooker',
    'Fitness Tracker', 'Smart Thermostat', 'Smart Light Bulb', 'Home Security Camera', 'Smart Lock',
    'Robot Mop', 'Air Fryer', 'Electric Toothbrush', 'Hair Dryer', 'Treadmill', 'Refrigerator'
]

def get_product_price(product_name, year):
    base_price = random.uniform(10, 100)
    fluctuation = (year - 2010) * random.uniform(1, 2)
    return round(base_price + fluctuation, 2)

def generate_graph(prices, product_names):
    years = list(range(2010, 2026))
    plt.figure(figsize=(12, 6))
    for i, product in enumerate(product_names):
        plt.plot(years, prices[i], marker='o', label=product)
    plt.title('Real-Time Product Price Monitoring (2010-2025)', fontsize=16)
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Price ($)', fontsize=12)
    plt.xticks(rotation=45, fontsize=10)
    plt.yticks(fontsize=10)
    plt.legend(fontsize=10)
    plt.grid(True)
    img = BytesIO()
    plt.tight_layout()
    plt.savefig(img, format='png')
    plt.close()
    img.seek(0)
    return base64.b64encode(img.getvalue()).decode('utf-8')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        password = request.form['password']
        if password == COMPLEX_PASSWORD:
            return redirect(url_for('index'))
        else:
            flash('Invalid password. Please try again.', 'danger')
    return render_template_string('''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Login</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
        <style>
            body { background: linear-gradient(135deg, #6fa3ef, #ff9e2c, #ffba5c); color: #fff; font-family: Arial, sans-serif; font-size: 18px;}
            h2 { font-size: 40px; text-align: center; margin-bottom: 40px;}
            .container { max-width: 400px; margin-top: 100px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Login</h2>
            <form method="POST">
                <div class="mb-3">
                    <label for="password" class="form-label">Enter Password</label>
                    <input type="password" class="form-control" id="password" name="password" required>
                </div>
                <button type="submit" class="btn btn-primary w-100">Login</button>
            </form>
            <br>
            <a href="/" class="text-center d-block">Back to Home</a>
        </div>
    </body>
    </html>
    ''')

@app.route('/', methods=['GET', 'POST'])
def index():
    product_name = None
    prices = []
    graph_base64 = None
    year_price_data = []

    if request.method == 'POST':
        product_name = request.form.get('product_name')

        # Simulate 20-second slow progress bar
        total_time = 20  # seconds
        increments = 100
        sleep_time = total_time / increments
        for i in range(1, increments + 1):
            time.sleep(sleep_time)
            print(f"Progress: {i}%")  # Terminal progress

        # Price fetching after simulated progress
        product_prices = [get_product_price(product_name, year) for year in range(2010, 2026)]
        prices.append(product_prices)
        year_price_data = list(zip(range(2010, 2026), product_prices))
        graph_base64 = generate_graph(prices, [product_name])

    html_template = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Real-Time Product Price Monitoring</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
        <style>
            body { background: linear-gradient(135deg, #f0b3ff, #6fa3ef, #4e92e3); color: #fff; font-family: Arial, sans-serif; font-size: 18px;}
            h1 { font-size: 50px; text-align: center; margin-bottom: 40px; font-family: 'Courier New', Courier, monospace; font-weight: bold; color: #333; text-shadow: 3px 3px 15px rgba(255, 255, 255, 0.7);}
            .container { margin-top: 50px; }
            h2, h3 { color: #fff; text-align: center; font-size: 24px; }
            ul { font-size: 20px; }
            .progress { height: 25px; margin-bottom: 20px; }
            .progress-bar { width: 0%; }
        </style>
        <script>
            function animateProgress() {
                let elem = document.getElementById("progress-bar");
                let width = 0;
                let id = setInterval(frame, 200); // 20 seconds for full
                function frame() {
                    if (width >= 100) {
                        clearInterval(id);
                    } else {
                        width++;
                        elem.style.width = width + '%';
                        elem.innerHTML = width + '%';
                    }
                }
            }
            window.onload = animateProgress;
        </script>
    </head>
    <body>
        <div class="container">
            <h1>Real-Time Product Price Monitoring</h1>

            <form method="POST">
                <div class="mb-3">
                    <label for="product_name" class="form-label">Select a Product</label>
                    <select class="form-select" id="product_name" name="product_name" required>
                        <option value="">-- Select a Product --</option>
                        {% for product in products %}
                        <option value="{{ product }}">{{ product }}</option>
                        {% endfor %}
                    </select>
                </div>
                <button type="submit" class="btn btn-light">Submit</button>
            </form>

            {% if product_name %}
            <div class="progress mt-3">
                <div id="progress-bar" class="progress-bar bg-success text-dark" role="progressbar">0%</div>
            </div>

            <h2 class="mt-4">Selected Product: {{ product_name }}</h2>
            <h3 class="mt-3">Price Monitoring (2010-2025):</h3>
            <ul class="list-group">
                {% for year, price in year_price_data %}
                    <li class="list-group-item">Year: {{ year }} - Price: ${{ price }}</li>
                {% endfor %}
            </ul>

            <h3 class="mt-4">Price Monitoring Graph:</h3>
            <div class="text-center">
                <img src="data:image/png;base64,{{ graph_base64 }}" alt="Price Monitoring Graph" class="img-fluid">
            </div>
            {% endif %}
        </div>
    </body>
    </html>
    '''

    return render_template_string(html_template, products=PRODUCTS, product_name=product_name, prices=prices,
                                  graph_base64=graph_base64, year_price_data=year_price_data)

if __name__ == '__main__':
    app.run(debug=True)
