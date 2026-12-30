#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Andrii Co.
# SPDX-License-Identifier: PolyForm-Small-Business-1.0.0
"""Stands in for Google Cloud, AWS and OpenBao, for test.sh: their secret managers, their sign-in and their metadata servers.

    stand_ins.py FOLDER

It is written from the services' documentation and with Python's library alone, so that it checks secretfetch independently: the
signature of AWS, the signed token of a Google service account (with openssl) and all fields. It is no secret manager to use.

FOLDER has cert.pem and key.pem for TLS, account.pub with the public key of the service account, and what the services hold:
secret and second, which test.sh changes. `trouble` in it makes things go wrong. Each request adds a line to `seen`.
"""
import base64, hashlib, hmac, http.server, json, os, socket, socketserver, ssl, struct, subprocess, sys, tempfile, threading, time, urllib.parse

HERE = sys.argv[1]
NAMES = {
    'secretmanager.googleapis.com', 'secretmanager.europe-west1.rep.googleapis.com', 'oauth2.googleapis.com',
    'secretsmanager.eu-west-1.amazonaws.com', 'bao.test', 'wrong.test',
}
# From the examples in AWS's documentation.
KEY_ID, KEY, SESSION = 'AKIAIOSFODNN7EXAMPLE', 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY', 'IQoJb3JpZ2luX2VjEXAMPLETOKEN=='
lock = threading.Lock()


def read(name):
    try:
        with open(os.path.join(HERE, name), 'rb') as f:
            return f.read()
    except FileNotFoundError:
        return b''


def trouble():
    return read('trouble').decode().strip()


def crc32c(data):
    """RFC 3720, by a table."""
    table = []
    for n in range(256):
        for _ in range(8):
            n = n >> 1 ^ (0x82F63B78 if n & 1 else 0)
        table.append(n)
    c = 0xFFFFFFFF
    for b in data:
        c = c >> 8 ^ table[(c ^ b) & 255]
    return c ^ 0xFFFFFFFF


def unbase64url(text):
    return base64.urlsafe_b64decode(text + '=' * (-len(text) % 4))


def signed_by_account(assertion):
    """Whether a JWT is signed by the service account, and says what Google asks for."""
    head, claims, signature = assertion.split('.')
    with tempfile.NamedTemporaryFile() as f:
        f.write(unbase64url(signature)); f.flush()
        done = subprocess.run(['openssl', 'dgst', '-sha256', '-verify', f'{HERE}/account.pub', '-signature', f.name],
                              input=f'{head}.{claims}'.encode(), capture_output=True)
    said = json.loads(unbase64url(claims))
    return (done.returncode == 0 and json.loads(unbase64url(head)) == {'alg': 'RS256', 'typ': 'JWT', 'kid': 'kid1'}
            and said['iss'] == 'fetch@shop.iam.gserviceaccount.com' and said['aud'] == 'https://oauth2.googleapis.com/token'
            and 'https://www.googleapis.com/auth/cloud-platform' in said['scope'].split() and abs(said['iat'] - time.time()) < 60
            and said['iat'] < said['exp'] <= said['iat'] + 3600)


class Service(http.server.BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def log_message(self, *_):
        pass

    def reply(self, status, body, kind='application/json'):
        body = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.close_connection = True
        self.send_response(status)
        self.send_header('Content-Type', kind)
        self.send_header('Connection', 'close')
        if trouble() == 'chunked':
            self.send_header('Transfer-Encoding', 'chunked')
            self.end_headers()
            for i in range(0, len(body), 7):
                self.wfile.write(b'%x\r\n%s\r\n' % (len(body[i:i + 7]), body[i:i + 7]))
            self.wfile.write(b'0\r\n\r\n')
            return
        cut = trouble() == 'cut' and self.server.server_port != 80
        self.send_header('Content-Length', str(len(body) + (5 if cut else 0)))
        self.end_headers()
        self.wfile.write(body)

    def handle_all(self):
        body = self.rfile.read(int(self.headers.get('Content-Length', 0)))
        host = self.headers['Host']
        with lock, open(f'{HERE}/seen', 'a') as f:
            print(self.command, host, self.path, file=f)
        try:
            if self.server.server_port == 80:
                return self.metadata(self.server.server_address[0])
            name, _, port = host.partition(':')
            if (port or '443') != str(self.server.server_port):
                return self.reply(421, {})
            if trouble().startswith('busy') and 'oauth' not in host:
                left = int(trouble().split()[1])
                if left:
                    open(f'{HERE}/trouble', 'w').write(f'busy {left - 1}')
                    return self.reply(503, {})
            if name == 'oauth2.googleapis.com':
                return self.sign_in(body)
            if name.startswith('secretmanager.'):
                return self.google(name)
            if name.startswith('secretsmanager.'):
                return self.aws(host, body)
            return self.bao(body)
        except Exception as e:  # A request that isn't in the documented form.
            print('stand_ins:', self.command, self.path, repr(e), file=sys.stderr, flush=True)
            self.reply(400, {})

    do_GET = do_POST = do_PUT = handle_all

    # ---- Metadata servers.
    def metadata(self, address):
        get, h = self.command == 'GET', self.headers
        if address == '169.254.170.2':
            return self.reply(200, self.keys()) if get and self.path == '/v2/credentials/7' else self.reply(404, {})
        if address == '169.254.170.23':
            good = get and self.path == '/v1/credentials' and h['Authorization'] == 'pod.token'
            return self.reply(200, self.keys()) if good else self.reply(401, {})
        if self.path == '/computeMetadata/v1/instance/service-accounts/default/token':
            good = get and h['Metadata-Flavor'] == 'Google'
            return self.reply(200, {'access_token': 'ya29.machine', 'expires_in': 3599, 'token_type': 'Bearer'}) if good else self.reply(403, {})
        if self.path == '/latest/api/token':
            good = self.command == 'PUT' and 1 <= int(h['X-aws-ec2-metadata-token-ttl-seconds']) <= 21600
            return self.reply(200, b'SESSION==', 'text/plain') if good else self.reply(400, {})
        if h['X-aws-ec2-metadata-token'] != 'SESSION==':
            return self.reply(401, {})
        role = '/latest/meta-data/iam/security-credentials/'
        return {role: lambda: self.reply(200, b'web-role', 'text/plain'), role + 'web-role': lambda: self.reply(200, self.keys()),
                '/latest/meta-data/placement/region': lambda: self.reply(200, b'eu-west-1', 'text/plain')}.get(self.path, lambda: self.reply(404, {}))()

    def keys(self):
        return {'Code': 'Success', 'Type': 'AWS-HMAC', 'AccessKeyId': KEY_ID, 'SecretAccessKey': KEY, 'Token': SESSION, 'Expiration': '2037-01-01T00:00:00Z'}

    # ---- Google.
    def sign_in(self, body):
        form = {k: v[0] for k, v in urllib.parse.parse_qs(body.decode(), strict_parsing=True).items()}
        if self.path != '/token' or self.headers['Content-Type'] != 'application/x-www-form-urlencoded':
            return self.reply(404, {})
        if form['grant_type'] == 'refresh_token':
            good, token = form == {'grant_type': 'refresh_token', 'client_id': 'id', 'client_secret': 's', 'refresh_token': '1//r'}, 'ya29.user'
        else:
            good, token = form['grant_type'] == 'urn:ietf:params:oauth:grant-type:jwt-bearer' and signed_by_account(form['assertion']), 'ya29.account'
        self.reply(200, {'access_token': token, 'expires_in': 3599, 'token_type': 'Bearer'}) if good else self.reply(400, {'error': 'invalid_grant'})

    def google(self, host):
        wanted = {
            ('secretmanager.googleapis.com', '/v1/projects/shop/secrets/web/versions/latest:access', 'Bearer ya29.machine'): 'secret',
            ('secretmanager.googleapis.com', '/v1/projects/shop/secrets/second/versions/latest:access', 'Bearer ya29.machine'): 'second',
            ('secretmanager.europe-west1.rep.googleapis.com', '/v1/projects/shop/locations/europe-west1/secrets/web/versions/3:access', 'Bearer ya29.account'): 'secret',
            ('secretmanager.googleapis.com', '/v1/projects/shop/secrets/web/versions/latest:access', 'Bearer ya29.user'): 'secret',
        }.get((host, self.path, self.headers['Authorization']))
        if not wanted or self.command != 'GET':
            return self.reply(403, {'error': {'code': 403, 'message': 'Permission denied', 'status': 'PERMISSION_DENIED'}})
        data = read(wanted)
        crc = crc32c(data) ^ (1 if trouble() == 'damaged' else 0)
        self.reply(200, {'name': self.path[4:], 'payload': {'data': base64.b64encode(data).decode(), 'dataCrc32c': str(crc)}})

    # ---- AWS.
    def aws(self, host, body):
        """Signature Version 4, as in https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv-create-signed-request.html"""
        h = self.headers
        scheme, rest = h['Authorization'].split(' ', 1)
        parts = dict(p.split('=', 1) for p in rest.split(', '))
        who, day, region, service, last = parts['Credential'].split('/')
        names = parts['SignedHeaders'].split(';')
        lines = ''.join(f'{n}:{" ".join(h[n].split())}\n' for n in names)
        request = '\n'.join([self.command, self.path, '', lines, ';'.join(names), hashlib.sha256(body).hexdigest()])
        scope = '/'.join([day, region, service, last])
        text = '\n'.join(['AWS4-HMAC-SHA256', h['X-Amz-Date'], scope, hashlib.sha256(request.encode()).hexdigest()])
        k = ('AWS4' + KEY).encode()
        for part in (day, region, service, last, text):
            k, full = hmac.digest(k, part.encode(), 'sha256'), hmac.new(k, part.encode(), 'sha256').hexdigest()
        must = {'host', 'x-amz-date', 'x-amz-target', 'content-type'} | ({'x-amz-security-token'} if 'X-Amz-Security-Token' in h else set())
        skew = abs(time.time() - __import__('calendar').timegm(time.strptime(h['X-Amz-Date'], '%Y%m%dT%H%M%SZ')))
        good = (scheme == 'AWS4-HMAC-SHA256' and who == KEY_ID and scope == f'{h["X-Amz-Date"][:8]}/eu-west-1/secretsmanager/aws4_request'
                and hmac.compare_digest(full, parts['Signature']) and names == sorted(names) and must <= set(names) and skew < 300
                and h.get('X-Amz-Security-Token', SESSION) == SESSION and host == 'secretsmanager.eu-west-1.amazonaws.com')
        if not good:
            return self.reply(400, {'__type': 'InvalidSignatureException', 'message': 'The request signature does not match'})
        if h['X-Amz-Target'] != 'secretsmanager.GetSecretValue' or h['Content-Type'] != 'application/x-amz-json-1.1' or self.path != '/' or self.command != 'POST':
            return self.reply(400, {'__type': 'UnknownOperationException'})
        name = json.loads(body)['SecretId']
        secret = read('secret')
        found = {'web': {'SecretString': secret.decode()}, 'bytes': {'SecretBinary': base64.b64encode(secret).decode()},
                 'json': {'SecretString': json.dumps({'user': 'web', 'pem': secret.decode()})},
                 'arn:aws:secretsmanager:eu-west-1:123456789012:secret:web-a1b2c3': {'SecretString': secret.decode()}}.get(name)
        if not found:
            return self.reply(400, {'__type': 'ResourceNotFoundException', 'Message': "Secrets Manager can't find the specified secret."})
        self.reply(200, {'ARN': 'arn', 'Name': name, 'VersionId': 'v', 'VersionStages': ['AWSCURRENT'], 'CreatedDate': 1.5e9} | found)

    # ---- OpenBao.
    def bao(self, body):
        h = self.headers
        if h['X-Vault-Request'] != 'true':
            return self.reply(400, {'errors': ['no X-Vault-Request']})
        token = {'auth': {'client_token': 's.login', 'policies': ['default'], 'lease_duration': 3600, 'renewable': True}}
        logins = {'/v1/auth/kubernetes/login': {'jwt': 'pod.token', 'role': 'web'}, '/v1/auth/ci/login': {'jwt': 'ci.token', 'role': 'ci'},
                  '/v1/auth/approle/login': {'role_id': 'r-1', 'secret_id': 's-1'}}
        if self.path in logins:
            good = self.command == 'POST' and json.loads(body) == logins[self.path]
            return self.reply(200, token) if good else self.reply(403, {'errors': ['permission denied']})
        if h['X-Vault-Token'] not in ('s.login', 's.file'):
            return self.reply(403, {'errors': ['permission denied']})
        if self.path == '/v1/auth/token/revoke-self' and self.command == 'POST':
            return self.reply(204, b'')
        secret = read('secret')
        meta = {'created_time': '2026-12-28T00:00:00Z', 'deletion_time': '', 'destroyed': False, 'version': 2}
        found = {('/v1/secret/data/web', None): {'data': {'pem': secret.decode()}, 'metadata': meta},
                 ('/v1/team/data/web', 'shop/'): {'data': {'pem': secret.decode()}, 'metadata': meta},
                 ('/v1/kv/web', None): {'b64': base64.b64encode(secret).decode()}}.get((self.path, h['X-Vault-Namespace']))
        if not found or self.command != 'GET':
            return self.reply(404, {'errors': []})
        self.reply(200, {'request_id': 'x', 'lease_duration': 0, 'renewable': False, 'data': found, 'auth': None})


class Server(http.server.ThreadingHTTPServer):
    daemon_threads = True

    def server_bind(self):
        # Without the name of the address, which http.server asks DNS for.
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]

    def handle_error(self, *_):
        pass  # A client that doesn't trust the certificate ends the connection.


def dns():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(('127.0.0.77', 53))
    while True:
        q, who = s.recvfrom(4096)
        labels, i = [], 12
        while q[i]:
            labels.append(q[i + 1:i + 1 + q[i]]); i += 1 + q[i]
        question, name = q[12:i + 5], b'.'.join(labels).decode().lower()
        if name not in NAMES or trouble() == 'nodns':
            s.sendto(q[:2] + struct.pack('>5H', 0x8183, 1, 0, 0, 0) + question, who)
            continue
        place = struct.pack('>HIH', 1, 60, 4)
        if name.startswith('secretsmanager.'):
            # AWS's names lead to others by CNAME.
            other = b'\x02lb\x04test\x00'
            answer = b'\xc0\x0c' + struct.pack('>HHIH', 5, 1, 60, len(other)) + other + other + b'\x00\x01' + place + bytes([127, 0, 0, 1])
            n = 2
        else:
            answer = b'\xc0\x0c\x00\x01' + place + bytes([127, 0, 0, 1])
            n = 1
        s.sendto(q[:2] + struct.pack('>5H', 0x8180, 1, n, 0, 0) + question + answer, who)


def serve(address, port, tls=None):
    server = Server((address, port), Service)
    if tls:
        server.socket = tls.wrap_socket(server.socket, server_side=True, do_handshake_on_connect=False)
    threading.Thread(target=server.serve_forever, daemon=True).start()


tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
tls.minimum_version = ssl.TLSVersion.TLSv1_3
tls.load_cert_chain(f'{HERE}/cert.pem', f'{HERE}/key.pem')
for port in 443, 8200:
    serve('127.0.0.1', port, tls)
for address in '169.254.169.254', '169.254.170.2', '169.254.170.23':
    serve(address, 80)
open(f'{HERE}/ready', 'w').close()
dns()
