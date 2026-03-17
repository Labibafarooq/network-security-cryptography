import ssl
import socket

hostname = 'localhost'
port = 4443

# Create SSL context
context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
context.load_verify_locations(cafile="server00.crt")  # Trust the server certificate
context.check_hostname = True  # Validate hostname
context.verify_mode = ssl.CERT_REQUIRED  # Enforce certificate check

print("Connecting to server...")

try:
    # Create a socket connection
    with socket.create_connection((hostname, port)) as sock:
        # Wrap the socket with SSL
        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
            print("SSL handshake successful.")
            ssock.sendall(b"Hello, Server")  # Send a test message

            # Receive data from server
            data = ssock.recv(1024)
            print(f"Received: {data.decode('utf-8')}")  # Decode and print the received data

except Exception as e:
    print(f"Error: {e}")  # Handle exceptions gracefully
