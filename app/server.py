
import csv
import json
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse

from validation import validate_csv


ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = ROOT / "outputs" / "validated-practice-data.csv"
STATIC_DIR = ROOT / "app" / "static"

HOST = "127.0.0.1"
PORT = 8000


def load_data():
    """Validate and load the prepared working dataset."""

    records, errors = validate_csv(INPUT_FILE)

    if errors:
        raise ValueError("; ".join(errors))

    for row in records:
        row["requests"] = int(row["requests"])
        row["storage_gb"] = int(row["storage_gb"])
        row["unit_cost"] = float(row["unit_cost"])

    return records


class DemoHandler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        body = json.dumps(data, indent=2).encode("utf-8")

        self.send_response(status)
        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path

        if path == "/api/data":
            try:
                records = load_data()

                components = sorted({
                    row["component"] for row in records
                })

                environments = sorted({
                    row["environment"] for row in records
                })

                summary = {
                    "total_records": len(records),

                    "total_requests": sum(
                        row["requests"] for row in records
                    ),

                    "total_storage_gb": sum(
                        row["storage_gb"] for row in records
                    ),

                    "average_unit_cost": round(
                        sum(row["unit_cost"] for row in records)
                        / len(records), 2
                    ) if records else 0,

                    "components": components,
                    "environments": environments
                }

                self.send_json({
                    "status": "success",
                    "summary": summary,
                    "records": records
                })

            except (OSError, ValueError, csv.Error) as error:
                self.send_json({
                    "status": "error",
                    "message": str(error)
                }, 500)

        elif path in ("/", "/index.html"):
            file_path = STATIC_DIR / "index.html"

            if not file_path.is_file():
                self.send_error(
                    404,
                    "Dashboard file not found."
                )
                return

            content = file_path.read_bytes()

            self.send_response(200)
            self.send_header(
                "Content-Type",
                "text/html; charset=utf-8"
            )
            self.send_header(
                "Content-Length",
                str(len(content))
            )
            self.end_headers()
            self.wfile.write(content)

        else:
            self.send_error(404, "Not found.")

    def log_message(self, format, *args):
        print("[DEMO]", format % args)


if __name__ == "__main__":

    if not INPUT_FILE.is_file():
        raise SystemExit(
            "Validated output not found.\n"
            "Please run: python app/prepare_data.py"
        )

    if not (STATIC_DIR / "index.html").is_file():
        raise SystemExit(
            "Dashboard HTML file not found in app/static/."
        )

    print(f"Demo server running at http://{HOST}:{PORT}")
    print("Data source: outputs/validated-practice-data.csv")
    print("Press Ctrl+C to stop the server.")

    server = HTTPServer((HOST, PORT), DemoHandler)

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nStopping demo server...")

    finally:
        server.server_close()
