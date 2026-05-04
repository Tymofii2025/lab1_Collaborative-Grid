from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_grid_key'
socketio = SocketIO(app, cors_allowed_origins="*")

ROWS = 60
COLS = 100

grid_state = set()

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    active_cells = [{"row": r, "col": c} for r, c in grid_state]
    emit('state_init', {
        "rows": ROWS,
        "cols": COLS,
        "active": active_cells
    })

@socketio.on('toggle_cell')
def handle_toggle_cell(payload):
    row = payload.get('row')
    col = payload.get('col')

    if not isinstance(row, int) or not isinstance(col, int):
        emit('server_error', {"message": "Некоректний тип координат."})
        return

    if not (0 <= row < ROWS and 0 <= col < COLS):
        emit('server_error', {"message": "Координати поза межами поля."})
        return


    cell = (row, col)
    if cell in grid_state:
        grid_state.remove(cell)
        new_state = 0 
    else:
        grid_state.add(cell)
        new_state = 1 

    emit('cell_updated', {
        "row": row,
        "col": col,
        "state": new_state
    }, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, debug=True)