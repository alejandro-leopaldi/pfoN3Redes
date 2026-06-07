import socket
from concurrent.futures import ThreadPoolExecutor

HOST = "127.0.0.1"
PORT = 5001

executor = ThreadPoolExecutor(max_workers=5)

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server.bind((HOST, PORT))
server.listen()

print(f"Servidor escuchando en puerto {PORT}")


def procesar_cliente(conn, addr):

    tarea = conn.recv(1024).decode()

    print(f"Tarea recibida desde {addr}: {tarea}")

    resultado = tarea.upper()

    conn.send(
        f"Resultado: {resultado}".encode()
    )

    conn.close()


while True:

    conn, addr = server.accept()

    executor.submit(
        procesar_cliente,
        conn,
        addr
    )