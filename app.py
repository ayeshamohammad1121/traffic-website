from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ---------------- LOGIN ----------------
@app.route('/', methods=['GET', 'POST'])
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        return redirect(url_for('form'))  # go to form page
    return render_template('login.html')


# ---------------- FORM PAGE ----------------
@app.route('/form', methods=['GET', 'POST'])
def form():
    return render_template('form.html')


# ---------------- PREDICTION ----------------
@app.route('/predict', methods=['POST'])
def predict():
    area = request.form['area']
    hour = int(request.form['hour'])

    # ---- LOGIC ----
    if area in ["Gachibowli", "Madhapur", "Hitech City"] and (8 <= hour <= 10):
        traffic = "High Traffic"
        suggestion = "Heavy congestion expected. Try alternate routes."

    elif area == "Charminar" and (10 <= hour <= 20):
        traffic = "High Traffic"
        suggestion = "Crowded area. Expect delays."

    elif area == "Highway" and (0 <= hour <= 6):
        traffic = "Low Traffic"
        suggestion = "Smooth travel. Best time to go."

    else:
        traffic = "Moderate Traffic"
        suggestion = "Normal traffic conditions."

    return render_template(
        'result.html',
        area=area,
        hour=hour,
        traffic=traffic,
        suggestion=suggestion
    )


# ---------------- RUN APP ----------------
if __name__ == '__main__':
    app.run(debug=True)