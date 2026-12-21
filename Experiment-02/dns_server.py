
import socket

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 5000

# Create a TCP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Allow address reuse
server_socket.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

try:
    # Bind socket to address
    server_socket.bind((HOST, PORT))

    # Listen for client connections
    server_socket.listen(5)

    print("DNS Server is running...")
    print("Waiting for client connection...")

    while True:
        # Accept client connection
        client_socket, address = server_socket.accept()
        print("Connected to:", address)

        try:
            # Receive domain name from client
            domain = client_socket.recv(1024).decode("utf-8").strip()
            print("Received domain:", domain)

            if not domain:
                response = "Error: Empty domain name."

            else:
                # Resolve domain name into IPv4 addresses
                ip_addresses = socket.gethostbyname_ex(domain)[2]

                if ip_addresses:
                    response = "IP Address(es): " + ", ".join(ip_addresses)
                else:
                    response = "No IP address found."

        except socket.gaierror:
            response = "Error: Domain name could not be resolved."

        except UnicodeDecodeError:
            response = "Error: Invalid query received."

        except OSError as error:
            response = "Network error: " + str(error)

        # Send result to client
        client_socket.sendall(response.encode("utf-8"))
        print("Response sent:", response)

        # Close client connection
        client_socket.close()

except KeyboardInterrupt:
    print("\nDNS Server stopped.")

except OSError as error:
    print("Server error:", error)

finally:
    server_socket.close()
