import http.server
import socketserver
import urllib.parse
import os

# --- Configuration ---
PORT = 8080 # The standard port for this simple HTTP server
HTML_CONTENT = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Insecure Login Test</title>
    <style>
        body { font-family: sans-serif; background-color: #f0f0f0; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .login-box { background: white; padding: 25px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1); width: 300px; text-align: center; }
        h2 { color: #cc0000; margin-bottom: 20px; }
        input[type="text"], input[type="password"] { width: 90%; padding: 10px; margin: 8px 0; border: 1px solid #ccc; border-radius: 4px; }
        input[type="submit"] { background-color: #cc0000; color: white; padding: 10px 15px; border: none; border-radius: 4px; cursor: pointer; width: 100%; }
        p { color: #cc0000; font-weight: bold; }
    </style>
</head>
<body>
    <div class="login-box">
        <h2>INSECURE LOGIN (HTTP)</h2>
        <p>DO NOT USE REAL CREDENTIALS!</p>
        <form method="POST" action="/login_submit">
            <input type="text" name="username" placeholder="Username" required>
            <input type="password" name="password" placeholder="Password" required>
            <input type="submit" value="Submit Login">
        </form>
    </div>
</body>
</html>
"""

# --- Custom Request Handler ---
class SimpleHTTPHandler(http.server.SimpleHTTPRequestHandler):
    
    def do_GET(self):
        """Handle GET requests (serving the main page)."""
        if self.path == '/':
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(HTML_CONTENT.encode('utf-8'))
        else:
            self.send_error(404)

    def do_POST(self):
        """Handle POST requests (receiving form data)."""
        if self.path == '/login_submit':
            # 1. Read the length of the incoming data
            content_length = int(self.headers['Content-Length'])
            
            # 2. Read the raw POST data (this contains the credentials)
            post_data = self.rfile.read(content_length)
            
            # 3. Decode the data and log it (for demonstration)
            data_string = post_data.decode('utf-8')
            print("-" * 50)
            print("SERVER RECEIVED (This is the plaintext sent by the browser):")
            print(data_string)
            print("-" * 50)

            # 4. Send a basic response page back to the browser
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            
            response_html = f"""
            <html><body>
            <h2>Login Attempt Received!</h2>
            <p>The server received the following data (unencrypted):</p>
            <pre>{data_string}</pre>
            <p>Check Wireshark for the packet containing this data!</p>
            <a href="/">Try Again</a>
            </body></html>
            """
            self.wfile.write(response_html.encode('utf-8'))
        else:
            self.send_error(404)

# --- Server Start ---
def run_server():
    """Starts the simple HTTP server."""
    try:
        # We must use localhost/127.0.0.1 for this loopback capture to work
        with socketserver.TCPServer(("127.0.0.1", PORT), SimpleHTTPHandler) as httpd:
            print(f"--- INSECURE HTTP SERVER RUNNING ---")
            print(f"Go to: http://127.0.0.1:{PORT} in your browser.")
            print(f"Press Ctrl+C to stop the server.")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    except Exception as e:
        print(f"Error starting server: {e}")

if __name__ == "__main__":
    run_server()
