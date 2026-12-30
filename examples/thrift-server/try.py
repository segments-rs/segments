# SPDX-FileCopyrightText: 2026 Andrii Co.
# SPDX-License-Identifier: PolyForm-Small-Business-1.0.0

"""Starts thrift-server as systemd does, one process for each connection, and talks to it with Python's TLS:

    bazel build //examples/thrift-server:thrift_server
    python3 examples/thrift-server/try.py bazel-bin/examples/thrift-server/thrift_server

With the folder that holds Apache's own Python library, the package `thrift`, as a second argument, it also does what apache.py says.

It makes a key and a certificate for this run with openssl, listens on 127.0.0.1 only, and takes about 15 seconds. The calls and what
has to come back are those of tools/vectors/thrift_server_tests.py. Run it from the repository's root."""
import concurrent.futures, glob, http.client, os, socket, ssl, subprocess, sys, tempfile, threading, time
sys.path.insert(0, "tools/vectors")
from thrift_server_tests import BINARY, CALL, CASES, COMPACT, REPLY, many, message, two
from thrift_wire_tests import varint

MOST = 1 << 20
# What LimitAS in thrift-server@.service allows, in KiB.
ADDRESSES = 320 << 10
bad = []

def tell(name, ok, more=""):
    print("ok  " if ok else "FAIL", name, f"({more})" if more else "", flush=True)
    if not ok:
        bad.append(name)

def serve(listener, program, folder, log):
    while True:
        try:
            connection, _ = listener.accept()
        except OSError:
            return
        command = f'ulimit -v {ADDRESSES}; exec "$0" 3<"$1/key.der" 4<"$1/chain.der"'
        process = subprocess.Popen(["bash", "-c", command, program, folder], stdin=connection, stdout=connection, stderr=log)
        connection.close()
        threading.Thread(target=process.wait).start()

def head(size, *more):
    return "\r\n".join(["POST /numbers HTTP/1.1", "Host: localhost", "Content-Type: application/x-thrift", f"Content-Length: {size}",
                        *more, "", ""]).encode()

def rest(s):
    """All until the server ends the connection. A connection that is reset ends in b"!"."""
    out = b""
    while True:
        try:
            b = s.recv(65536)
        except OSError:
            return out + b"!"
        if not b:
            return out
        out += b

def peak():
    """The most memory that any of the running servers has used."""
    most = 0
    for p in glob.glob("/proc/[0-9]*/status"):
        try:
            text = open(p).read()
        except OSError:
            continue
        if text.startswith("Name:\tthrift_server"):
            most = max([most] + [int(line.split()[1]) for line in text.splitlines() if line.startswith("VmHWM")])
    return most

def main(program, library=None):
    with tempfile.TemporaryDirectory() as folder:
        run = lambda *a, **k: subprocess.run(a, check=True, capture_output=True, **k).stdout
        pem = run("openssl", "ecparam", "-name", "prime256v1", "-genkey", "-noout")
        run("openssl", "pkcs8", "-topk8", "-nocrypt", "-outform", "DER", "-out", f"{folder}/key.der", input=pem)
        run("openssl", "req", "-x509", "-key", f"{folder}/key.der", "-keyform", "DER", "-subj", "/CN=localhost", "-addext",
            "subjectAltName=DNS:localhost", "-days", "2", "-out", f"{folder}/chain.pem")
        run("openssl", "x509", "-in", f"{folder}/chain.pem", "-outform", "DER", "-out", f"{folder}/chain.der")
        trusted = ssl.create_default_context(cafile=f"{folder}/chain.pem")
        with socket.create_server(("127.0.0.1", 0), backlog=64) as listener, open(f"{folder}/log", "wb") as log:
            threading.Thread(target=serve, args=(listener, program, folder, log), daemon=True).start()
            check(listener.getsockname()[1], trusted, library)
            listener.shutdown(socket.SHUT_RDWR)
    print("ALL OK" if not bad else f"FAILED: {', '.join(bad)}")
    return 1 if bad else 0

def check(port, trusted, library):
    plain = lambda: socket.create_connection(("127.0.0.1", port), 20)
    raw = lambda: trusted.wrap_socket(plain(), server_hostname="localhost")
    client = lambda: http.client.HTTPSConnection("localhost", port, context=trusted, timeout=30)
    kind = {"Content-Type": "application/x-thrift"}

    def ask(*pieces):
        s = raw()
        for piece in pieces:
            s.sendall(piece)
        return rest(s)

    # What ends only when the server has waited long enough runs beside the rest.
    def silent():
        start = time.time()
        a = plain().recv(99)
        return "ends a connection where nobody speaks", a == b"" and 9 < time.time() - start < 14
    def half():
        start = time.time()
        a = ask(b"POST /num")
        return "gives up on half a head", a.startswith(b"HTTP/1.1 408 ") and 9 < time.time() - start < 14
    pool = concurrent.futures.ThreadPoolExecutor()
    slow = [pool.submit(silent), pool.submit(half)]

    c, n, wrong, start = client(), 0, 0, time.time()
    for p, meta in ((BINARY, False), (COMPACT, False), (BINARY, True), (COMPACT, True)):
        for act, method, arguments, answer in CASES:
            n += 1
            c.request("POST", "/numbers", message(p, meta, act, method, n, arguments), kind)
            own = c.sock
            r = c.getresponse()
            expected = message(p, meta, answer[0], method, n, answer[1]) if answer else b""
            wrong += (r.status, r.read(), r.headers["Content-Type"]) != (200, expected, "application/x-thrift") or c.sock is not own
    c.close()
    tell("every call in every protocol, over one connection", n == 72 and not wrong, f"{n} calls, {(time.time() - start) * 1000 / n:.1f} ms each")

    fill = lambda one: one * ((MOST - 200) // len(one))
    call = lambda p, body: message(p, False, CALL, b"add", 1, [])[:-1] + body
    for name, b, expected in (
        ("345,000 numbers", message(COMPACT, False, CALL, b"largest", 1, many(*range(345000))), message(COMPACT, False, REPLY, b"largest", 1, [(0, "i64", 344999)])),
        ("one long string", message(BINARY, False, CALL, b"ping", 1, [(1, "data", fill(b"x"))]), message(BINARY, False, REPLY, b"ping", 1, [])),
        ("a million empty structs", call(COMPACT, b"\x19\xfc" + varint(MOST - 200) + fill(b"\0") + b"\0"), None),
        ("one field again and again", call(BINARY, fill(b"\x0a\x00\x01" + b"\0" * 8) + b"\0"), None),
        ("structs 60 deep", call(BINARY, fill(b"\x0c\x00\x01" * 60 + b"\0" * 60) + b"\0"), None),
        ("a list that says more than there is", call(COMPACT, b"\x19\xf6" + varint(2**31 - 1) + fill(b"\x02")), None)):
        c, start = client(), time.time()
        c.request("POST", "/numbers", b, kind)
        r = c.getresponse()
        a, took, used = r.read(), time.time() - start, peak()
        tell(f"a call of {len(b)} bytes: {name}", r.status == 200 and expected in (None, a) and took < 5 and 0 < used < 8192, f"{took * 1000:.0f} ms, {used} KiB")
        c.close()

    one = lambda n: message(COMPACT, False, CALL, b"add", n, two(n, 40))
    sum_of = lambda n: message(COMPACT, False, REPLY, b"add", n, [(0, "i64", n + 40)])
    last = "Connection: close"
    a = ask(head(len(one(8))) + one(8) + head(len(one(9)), last) + one(9))
    tell("two requests at once", a.count(b"HTTP/1.1 200 OK") == 2 and sum_of(8) in a and a.endswith(sum_of(9)) and a.count(b"Connection: close") == 1)
    tell("a request in single bytes", ask(*(bytes([x]) for x in head(len(one(3)), last) + one(3))).endswith(sum_of(3)))
    s = raw()
    s.sendall(head(len(one(6)), "Expect: 100-continue", last))
    a = s.recv(4096)
    s.sendall(one(6))
    tell("a client that waits for a word before it sends the call", a == b"HTTP/1.1 100 Continue\r\n\r\n" and rest(s).endswith(sum_of(6)))

    for name, b, status in (
        ("GET", b"GET /numbers HTTP/1.1\r\nHost: localhost\r\n\r\n", 405),
        ("another path", head(0).replace(b"/numbers", b"/"), 404),
        ("another media type", head(0).replace(b"x-thrift", b"json"), 415),
        ("a call without its length", head(0).replace(b"Content-Length: 0\r\n", b""), 411),
        ("a call that is too long", head(MOST + 1), 413),
        ("what isn't Thrift", head(4) + b"abcd", 400),
        ("an empty call", head(0), 400),
        ("a call in chunks", b"POST /numbers HTTP/1.1\r\nHost: localhost\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\n", 501),
        ("two lengths", head(4, "Content-Length: 5"), 400),
        ("Thrift without HTTP", message(BINARY, False, CALL, b"ping", 1, []) + b"\r\n", 400),
        ("a long head", b"POST /numbers HTTP/1.1\r\nHost: localhost\r\n" + b"A: b\r\n" * 3000, 431)):
        a = ask(b)
        tell(f"refuses {name}", a.startswith(b"HTTP/1.1 %d " % status) and b"\r\nConnection: close\r\n" in a and not a.endswith(b"!"), status)
    tell("HEAD gets no body", ask(b"HEAD /numbers HTTP/1.1\r\nHost: localhost\r\n\r\n").endswith(b"\r\n\r\n"))
    for one_of in slow:
        tell(*one_of.result())

    if library:
        sys.path.append(library)
        import apache
        c = client()
        def post(b):
            c.request("POST", "/numbers", b, kind)
            return c.getresponse().read()
        apache.check(tell, post, port, trusted)
        c.close()

if __name__ == "__main__":
    sys.exit(main(*map(os.path.abspath, sys.argv[1:])))
