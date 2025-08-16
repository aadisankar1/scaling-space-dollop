import requests
import json
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler
host = "172.17.0.1"
port = 80
API_KEY = "mango-YcZPzVwVnVGqmWBjOziVBcpPiFawcEpvhNSLHvVwd"

class ADHTTP(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        content = path.lstrip("/")
        self.send_response(200)
        self.send_header("Content-type","application/json")
        self.end_headers()
        headers = {
            "accept": "application/json",
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "gpt-4.1",
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": content
                        },
                    ]
                }
            ]
        }
        try:
            response = requests.post("https://api.mangoi.in/v1/chat/completions", headers=headers, json=data)
            result = response.json()
            reply_json = result
            assistant_reply = reply_json["choices"][0]["message"]["content"]

            self.wfile.write(json.dumps({
                "Query":content,
                "Reply": assistant_reply
            }).encode("utf-8"))

        except Exception as e:
            self.wfile.write(json.dumps({
                "error": str(e)
            }).encode("utf-8"))
    def do_POST(self):
        self.send_response(200)
        self.send_header("Content-type","text/html")
        self.end_headers()
        self.wfile.write(open(main.html,"r").read(),"utf-8")

if __name__ == "__main__":
    Server = HTTPServer((host, port), ADHTTP)
    print(f"Server running at http://{host}:{port}.")
    try:
        Server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        Server.server_close()
        print("Server stopped.")