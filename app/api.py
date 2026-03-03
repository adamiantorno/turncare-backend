import json
import atexit

from flask import Flask, jsonify, request

from database_actions.database_actions import add_node_change, get_controls_history, get_node_state, get_curr_pressure
from hardware.bed import Bed


bed = Bed()
app = Flask(__name__)


@app.route('/controls/manual', methods=['POST'])
def manual_controls():
    data = json.loads(request.data)
    node = data['node']
    is_decrease = data['decrease']

    if node < 0 or node > 20:
        return f'node {node} does not exist!', 404

    if is_decrease:
        add_node_change(node, "decrease")
        return f'pressure in node {node} is being decreased', 202

    else:
        add_node_change(node, "default")
        return f'pressure in node {node} is being returned to normal', 202


@app.get('/controls/history')
def get_history():
    return jsonify(get_controls_history())


@app.get('/node/state')
def get_state():
    return jsonify(get_node_state())


@app.get('/node/pressure')
def get_pressures():
    return jsonify(get_curr_pressure())


@app.post('/controls/open_valve')
def open_valve():
    request_data = request.get_json()
    cell_id = request_data['cell_id']
    bed.open_valve(cell_id)
    return f"Opened Valve {cell_id}", 201


@app.post('/controls/close_valve')
def close_valve():
    request_data = request.get_json()
    cell_id = request_data['cell_id']
    bed.close_valve(cell_id)
    return f"Closed Valve {cell_id}", 201


@app.post('/controls/toggle_valve')
def toggle_valve():
    request_data = request.get_json()
    cell_id = request_data['cell_id']
    action = bed.toggle_valve(cell_id)
    return f"Toggled Valve {cell_id} - Action: {'Open' if action else 'Close'}"


@app.get('/update')
def update():
    CELL = 1
    bed.read_pressure(CELL)
    return f"OUTPUT for GPIO pin {bed.cells[CELL-1].sensor_pin}"


if __name__ == "__main__":
    atexit.register(bed.shutdown)
    app.run(debug=True, use_reloader=False, host="0.0.0.0")
