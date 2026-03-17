import ssl
import socket

hostname = 'localhost'
port = 4443

context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
context.load_cert_chain(certfile="bob.crt", keyfile="bob.key")
context.load_verify_locations(cafile="server00.crt")  # Ensure server is trusted

try:
    with socket.create_connection((hostname, port)) as sock:
        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
            print("SSL handshake successful.")
            ssock.sendall(b"Hello, Server")
            data = ssock.recv(1024)
            print(f"Received: {data.decode('utf-8')}")
except Exception as e:
    print(f"Error: {e}")
