from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Total parking slots
TOTAL_SLOTS = 5

# List to store parked vehicles
parked_vehicles = []

@app.route('/')
def home():
    available_slots = TOTAL_SLOTS - len(parked_vehicles)
    return render_template(
        'index.html',
        vehicles=parked_vehicles,
        available=available_slots
    )

@app.route('/park', methods=['POST'])
def park_vehicle():
    vehicle_no = request.form['vehicle_no']

    if len(parked_vehicles) < TOTAL_SLOTS:
        parked_vehicles.append(vehicle_no)

    return redirect('/')

@app.route('/remove', methods=['POST'])
def remove_vehicle():
    vehicle_no = request.form['vehicle_no']

    if vehicle_no in parked_vehicles:
        parked_vehicles.remove(vehicle_no)

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)