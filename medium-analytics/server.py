from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from datetime import datetime
from scraper import fetch_articles

class MetricsServer(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/metrics":
            articles = fetch_articles()
            data = {
                "total_articles": len(articles),
                "last_updated": str(datetime.now()).split('.')[0],
                "articles": articles
            }

            response = json.dumps(data, indent=4)

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(response.encode())

        else:
            self.send_error(404)

def run():
    server = HTTPServer(("0.0.0.0", 8000), MetricsServer)
    print("Server running at http://localhost:8000/metrics")
    server.serve_forever()

if __name__ == "__main__":
    run()

