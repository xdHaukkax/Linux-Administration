const net = require('net');
const fs = require('fs');

const LOG_FILE = '/var/log/tcp-logger/access.log';
const PORT = 31234;

const server = net.createServer((socket) => {
    socket.on('data', (data) => {
        const message = data.toString().trim();
        const logEntry = `${new Date().toISOString()} ${message}\n`;

        const fd = fs.openSync(
            LOG_FILE,
            fs.constants.O_WRONLY | fs.constants.O_APPEND
        );

        try {
            fs.writeSync(fd, logEntry);
        } finally {
            fs.closeSync(fd);
        }

        socket.write('Message logged\n');
    });
});

server.listen(PORT, '0.0.0.0', () => {
    console.log(`TCP logger listening on port ${PORT}`);
});
