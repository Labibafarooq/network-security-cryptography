import http.server  # Import http module
import ssl          # Import ssl module

hostname = 'localhost'
port = 4443

server_address = (hostname, port)

# Define a custom handler
class CustomHandler(http.server.SimpleHTTPRequestHandler):  # Reference http after import
    def do_GET(self):
        print(f"Request received from {self.client_address}")
        super().do_GET()

# Create HTTP server instance with CustomHandler
httpd = http.server.HTTPServer(server_address, CustomHandler)

# Create SSL context
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)

# Load the certificate and private key
context.load_cert_chain(certfile="server00.crt", keyfile="server00.key")

# Secure the server socket with the SSL context
httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

print(f"Server started on https://{hostname}:{port}")
httpd.serve_forever()
