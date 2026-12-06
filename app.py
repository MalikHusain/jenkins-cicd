
from http.server import BaseHTTPRequestHandler, HTTPServer


def greet():
    return "Hello from Jenkins CI/CD!"


def devops_message():
    return "Automatic deployment is working successfully!"


class RequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/health":
            message = "Application is healthy!"
            self.send_response(200)

        elif self.path == "/":
            message = greet() + "\n" + devops_message()
            self.send_response(200)

        else:
            message = "Page not found"
            self.send_response(404)

        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(message.encode())


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 5001), RequestHandler)

    print("Application running on port 5001")

    server.serve_forever()

