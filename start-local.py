"""Optional local static server. Run from any directory: python3 start-local.py."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from pathlib import Path
import webbrowser

root = Path(__file__).resolve().parent
url = "http://127.0.0.1:8000/"
if __name__ == "__main__":
    try:
        server = ThreadingHTTPServer(("127.0.0.1", 8000), partial(SimpleHTTPRequestHandler, directory=str(root)))
    except OSError as exc:
        raise SystemExit(f"Cannot start port 8000: {exc}. Close the existing server or use Live Server.")
    print(f"Research Atlas: {url}  (Ctrl+C to stop)")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
