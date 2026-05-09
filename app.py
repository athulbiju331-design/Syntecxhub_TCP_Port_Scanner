from flask import Flask, render_template, request
import socket
import threading

app = Flask(__name__)

open_ports = []


def scan_port(target, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((target, port))

    if result == 0:
        try:
            service = socket.getservbyport(port)
        except:
            service = "Unknown"

        open_ports.append((port, service))

    sock.close()


@app.route('/', methods=['GET', 'POST'])
def index():
    global open_ports
    open_ports = []

    if request.method == 'POST':
        target = request.form['target']
        start_port = int(request.form['start_port'])
        end_port = int(request.form['end_port'])

        threads = []

        for port in range(start_port, end_port + 1):
            thread = threading.Thread(target=scan_port, args=(target, port))
            threads.append(thread)
            thread.start()

        for thread in threads:
            thread.join()

        return render_template('index.html', results=open_ports)

    return render_template('index.html', results=None)


if __name__ == '__main__':
    app.run(debug=True)