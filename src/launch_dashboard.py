
import http.server
import socketserver
import threading
import webbrowser
from pathlib import Path

def launch_dashboard(port: int = 8000) -> None:
    dashboard_dir = Path(__file__).resolve().parent.parent / "dashboard"
    handler = http.server.SimpleHTTPRequestHandler
    current_dir = Path.cwd()

    import os
    os.chdir(dashboard_dir)
    httpd = socketserver.TCPServer(("", port), handler)

    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()

    url = f"http://127.0.0.1:{port}"
    print(f"Dashboard server started at {url}")
    webbrowser.open(url)

    try:
        input("Press Enter to stop the dashboard server...\n")
    finally:
        httpd.shutdown()
        httpd.server_close()
        os.chdir(current_dir)
