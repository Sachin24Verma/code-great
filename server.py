"""Small HTTP adapter; optimization is implemented in planner.cpp."""
import json
import os
import subprocess
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = Path(__file__).resolve().parent
ENGINE = ROOT / ('planner.exe' if os.name == 'nt' else 'planner')


def optimize(data):
    if not isinstance(data, dict):
        raise ValueError('Expected a JSON object.')
    budget, items = data.get('budget'), data.get('items')
    if type(budget) is not int or not 1 <= budget <= 20000:
        raise ValueError('Budget must be an integer from 1 to 20000.')
    if not isinstance(items, list) or not 1 <= len(items) <= 40:
        raise ValueError('Add between 1 and 40 items.')
    lines = [f'{budget} {len(items)}']
    for item in items:
        if not isinstance(item, dict):
            raise ValueError('Invalid item.')
        c, p = item.get('cost'), item.get('impact')
        if type(c) is not int or not 1 <= c <= 20000 or type(p) is not int or not 1 <= p <= 100:
            raise ValueError('Costs must be 1–20000 and priorities 1–100 (whole numbers).')
        lines.append(f'{c} {p}')
    result = subprocess.run([str(ENGINE)], input='\n'.join(lines)+'\n', text=True,
                            capture_output=True, timeout=5, check=True)
    return json.loads(result.stdout)


class Handler(BaseHTTPRequestHandler):
    def send(self, status, body, content_type='application/json; charset=utf-8'):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def reply(self, status, data):
        self.send(status, json.dumps(data).encode())

    def do_GET(self):
        if self.path == '/':
            self.send(200, (ROOT/'index.html').read_bytes(), 'text/html; charset=utf-8')
        elif self.path == '/health':
            self.reply(200, {'status': 'ok'})
        else:
            self.reply(404, {'error': 'Not found'})

    def do_POST(self):
        if self.path != '/api/plan':
            return self.reply(404, {'error': 'Not found'})
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if not 0 < length <= 20000:
                return self.reply(413, {'error': 'Invalid request size.'})
            data = json.loads(self.rfile.read(length))
            self.reply(200, optimize(data))
        except (ValueError, UnicodeError):
            self.reply(400, {'error': 'Invalid input. Check budget, costs and priorities.'})
        except (OSError, subprocess.SubprocessError):
            self.reply(500, {'error': 'Planner unavailable.'})

    def setup(self):
        super().setup()
        self.connection.settimeout(10)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', '8080'))
    print(f'AidWise listening on port {port}', flush=True)
    ThreadingHTTPServer(('0.0.0.0', port), Handler).serve_forever()
