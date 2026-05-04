const socket = io();
const container = document.getElementById('grid-container');
let cells = {}; 

socket.on('state_init', (data) => {
    container.innerHTML = ''; 
    const { rows, cols, active } = data;

    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            const cell = document.createElement('div');
            cell.className = 'cell';
            cell.dataset.row = r;
            cell.dataset.col = c;
            
            cell.onclick = () => {
                socket.emit('toggle_cell', { row: r, col: c });
            };

            container.appendChild(cell);
            cells[`${r}-${c}`] = cell;
        }
    }

    active.forEach(item => {
        const key = `${item.row}-${item.col}`;
        if (cells[key]) cells[key].classList.add('active');
    });
});

socket.on('cell_updated', (data) => {
    const key = `${data.row}-${data.col}`;
    const cell = cells[key];
    if (cell) {
        if (data.state === 1) {
            cell.classList.add('active');
        } else {
            cell.classList.remove('active');
        }
    }
});

socket.on('server_error', (data) => {
    alert("Помилка сервера: " + data.message);
});