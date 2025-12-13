from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import requests
import random, time, threading


app = Flask(__name__)
socketio = SocketIO(app)

ESP32_CAM_URLS = [
    "http://192.168.1.189",
    "http://192.168.1.198",
    "http://192.168.1.199",
]

tomato_img_url = '/static/images/tomatoes.jpg'

@app.route('/')
def home():
    return render_template('home.html', title="Home")

@app.route('/about')
def about():
    return render_template('about.html', title="About Us")

@app.route('/products')
def products():
    return render_template('products.html', title="Our Products")

@app.route('/contact')
def contact():
    return render_template('contact.html', title="Contact Us")

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', title="Agriculture Dashboard")


@app.route('/ping')
def ping():
    return 'pong', 200

@app.route('/Product_communication')
def product_communication():
    return render_template('product_communication.html', title="Product Communication")

@socketio.on('message')
def handle_message(data):
    print("Received:", data)
    # Broadcast to all clients (browser dashboards)
    socketio.emit('sensor_update', data)

@app.route("/Product_communication/dashboard")
def product_communication_dashboard():
    # Fetch sensor data from ESP32 cameras in parallel to avoid serial timeouts
    from concurrent.futures import ThreadPoolExecutor, as_completed

    def fetch(url):
        try:
            r = requests.get(f"{url}/data", timeout=2)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            return {"error": "No data", "detail": str(e)}

    sensor_data = []
    with ThreadPoolExecutor(max_workers=min(6, len(ESP32_CAM_URLS))) as exe:
        futures = {exe.submit(fetch, url): url for url in ESP32_CAM_URLS}
        for fut in as_completed(futures):
            sensor_data.append(fut.result())
    return render_template("product_communication.html",
                           cams=ESP32_CAM_URLS,
                           sensors=sensor_data)
def sensor_stream():
    while True:
        value = random.randint(200, 500)  # replace with real sensor read
        socketio.emit("sensor_update", {"time": time.strftime("%H:%M:%S"), "value": value})
        time.sleep(5)
if __name__ == '__main__':
    # run sensor stream thread as daemon so it exits with main process
    threading.Thread(target=sensor_stream, daemon=True).start()
    socketio.run(app, debug=True)

#if __name__ == '__main__':
#    app.run(debug=True)