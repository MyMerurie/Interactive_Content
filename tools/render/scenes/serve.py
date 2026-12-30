import http.server,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('out',exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def do_PUT(s):
        n=s.path.split('/')[-1]
        if not re.match(r'^[a-z0-9_]+\.(png|wav)$',n): s.send_error(400);return
        open('out/'+n,'wb').write(s.rfile.read(int(s.headers['Content-Length'])));s.send_response(204);s.end_headers()
    def log_message(s,*a):pass
http.server.ThreadingHTTPServer(('127.0.0.1',8774),H).serve_forever()
