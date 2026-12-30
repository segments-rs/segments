# SPDX-FileCopyrightText: 2026 Andrii Co.
# SPDX-License-Identifier: PolyForm-Small-Business-1.0.0

"""What try.py also does if it is given the folder of Apache's own Python library, the package `thrift` (Apache-2.0), which isn't part
of this repository:

- The library writes the same bytes as the encoder in tools/vectors, from which the tests of thrift_wire, thrift_call and the service
  come, and it reads them back.
- The server reads structs that the library made from random values.
- The library's client calls the server over HTTPS, in each protocol.

The structs of numbers.thrift are written out below, since the library doesn't contain Thrift's compiler."""
import concurrent.futures, os, random, struct, uuid
from thrift.Thrift import TApplicationException, TException, TMessageType, TType
from thrift.protocol.TBase import TBase, TExceptionBase
from thrift.protocol.TBinaryProtocol import TBinaryProtocol
from thrift.protocol.TCompactProtocol import TCompactProtocol
from thrift.protocol.TMultiplexedProtocol import TMultiplexedProtocol
from thrift.transport.THttpClient import THttpClient
from thrift.transport.TTransport import TFramedTransport, TMemoryBuffer
from thrift_call_tests import CALLS, message
from thrift_server_tests import BINARY, CALL, CASES, COMPACT, EXCEPTION, REPLY, failed
from thrift_wire_tests import fields, value

TYPES = dict(bool=TType.BOOL, i8=TType.BYTE, i16=TType.I16, i32=TType.I32, i64=TType.I64, double=TType.DOUBLE, data=TType.STRING,
             struct=TType.STRUCT, map=TType.MAP, set=TType.SET, list=TType.LIST, uuid=TType.UUID)
KINDS = {t: kind for kind, t in TYPES.items()}
PLAIN = dict(bool="Bool", i8="Byte", i16="I16", i32="I32", i64="I64", double="Double", data="Binary", uuid="Uuid")
PROTOCOLS = (
    ("Binary", BINARY, False, lambda t: TBinaryProtocol(t, strictRead=True)),
    ("Binary's old form", BINARY, True, lambda t: TBinaryProtocol(t, strictWrite=False)),
    ("Compact", COMPACT, False, TCompactProtocol))

def put(o, kind, v):
    """Writes a value, in the form that thrift_wire_tests.value takes, with the library."""
    if kind in PLAIN:
        getattr(o, "write" + PLAIN[kind])(v)
    elif kind == "struct":
        o.writeStructBegin("")
        for i, of, x in v:
            o.writeFieldBegin("", TYPES[of], i)
            put(o, of, x)
            o.writeFieldEnd()
        o.writeFieldStop()
        o.writeStructEnd()
    elif kind == "map":
        k, of, items = v
        o.writeMapBegin(TYPES[k], TYPES[of], len(items))
        for a, b in items:
            put(o, k, a)
            put(o, of, b)
        o.writeMapEnd()
    else:
        of, items = v
        begin, end = (o.writeListBegin, o.writeListEnd) if kind == "list" else (o.writeSetBegin, o.writeSetEnd)
        begin(TYPES[of], len(items))
        for x in items:
            put(o, of, x)
        end()

def get(i, kind):
    """Reads a value with the library. The Compact protocol doesn't say the types of an empty map."""
    if kind in PLAIN:
        return getattr(i, "read" + PLAIN[kind])()
    if kind == "struct":
        out = []
        i.readStructBegin()
        while True:
            _, t, n = i.readFieldBegin()
            if t == TType.STOP:
                i.readStructEnd()
                return out
            out.append((n, KINDS[t], get(i, KINDS[t])))
            i.readFieldEnd()
    if kind == "map":
        k, of, n = i.readMapBegin()
        items = [(get(i, KINDS[k]), get(i, KINDS[of])) for _ in range(n)]
        i.readMapEnd()
        return KINDS.get(k), KINDS.get(of), items
    begin, end = (i.readListBegin, i.readListEnd) if kind == "list" else (i.readSetBegin, i.readSetEnd)
    of, n = begin()
    items = [get(i, KINDS[of]) for _ in range(n)]
    end()
    return KINDS[of], items

def written(protocol, act, name, number, v):
    t = TMemoryBuffer()
    o = protocol(t)
    o.writeMessageBegin(name.decode(), act, number)
    put(o, "struct", v)
    o.writeMessageEnd()
    return t.getvalue()

def read(protocol, b):
    """What the library reads in a message, and what is left after it. If it refuses the message, that is the error."""
    t = TMemoryBuffer(b)
    i = protocol(t)
    try:
        name, act, number = i.readMessageBegin()
        v = get(i, "struct")
        i.readMessageEnd()
    except (TException, EOFError) as e:
        return e
    return act, name.encode(), number, v, t.read(1)

def same(a, b):
    """Whether two values are the same, but for the types of an empty map."""
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        if len(a) == len(b) == 3 and a[2] == b[2] == []:
            return True
        return len(a) == len(b) and all(map(same, a, b))
    return a == b

def some(r, deep, kind=None):
    """A random kind of value, and one of its values."""
    kind = kind or r.choice([k for k in TYPES if deep or k in PLAIN])
    of = r.choice([k for k in TYPES if deep > 1 or k in PLAIN])
    n = r.choice((0, 1, 2, 3, 14, 15, 16)) if of in PLAIN else r.randrange(3)
    several = lambda k: [some(r, deep - 1, k)[1] for _ in range(n)]
    size = dict(i8=8, i16=16, i32=32, i64=64).get(kind)
    if size:
        near = 1 << r.randrange(size)
        return kind, max(-2**(size - 1), min(2**(size - 1) - 1, r.choice((-1, 1)) * near + r.randrange(-1, 2)))
    if kind == "bool": return kind, r.random() < 0.5
    if kind == "double": return kind, r.choice((0.0, -1.5, 5e-324, 1.7976931348623157e308, float("inf"), r.uniform(-1e9, 1e9)))
    if kind == "data": return kind, r.randbytes(r.choice((0, 1, 127, 128, 300)))
    if kind == "uuid": return kind, uuid.UUID(bytes=r.randbytes(16))
    if kind == "map":
        k = r.choice(list(PLAIN))
        return kind, (k, of, list(zip(several(k), several(of))))
    if kind != "struct": return kind, (of, several(of))
    ids, last = [], 0
    for _ in range(r.randrange(6)):
        last = r.choice((last + r.randrange(1, 18), r.randrange(-2**15, 2**15)))
        if -2**15 <= last < 2**15:
            ids.append(last)
        else:
            last = 0
    return kind, [(i, *some(r, deep - 1)) for i in ids]

class Refused(TExceptionBase):
    thrift_spec = (None, (1, TType.STRING, "why", "UTF8", None))
    __slots__ = ("why",)
    def __init__(self, why=None):
        self.why = why

def structure(*spec):
    """A struct as Thrift's compiler makes it: a class with a slot for each field."""
    class Made(TBase):
        thrift_spec = spec
        __slots__ = tuple(field[2] for field in spec if field)
        def __init__(self, *values):
            for name, v in zip(self.__slots__, values + (None,) * len(self.__slots__)):
                setattr(self, name, v)
    return Made

NOTHING = structure()
I64 = lambda i, name: (i, TType.I64, name, None, None)
REFUSED = (1, TType.STRUCT, "refused", [Refused, Refused.thrift_spec], None)
METHODS = dict(
    ping=(NOTHING, NOTHING),
    add=(structure(None, I64(1, "a"), I64(2, "b")), structure(I64(0, "success"), REFUSED)),
    largest=(structure(None, (1, TType.LIST, "numbers", (TType.I64, None, False), None)), structure(I64(0, "success"), REFUSED)),
    sub=(structure(None, I64(1, "a"), I64(2, "b")), structure(I64(0, "success"))))

class Client:
    """What Thrift's compiler makes of a service: a method writes its arguments and reads its result or an exception."""
    def __init__(self, url, trusted, protocol, service=None):
        self.transport = THttpClient(url, ssl_context=trusted)
        self.transport.setTimeout(20000)
        self.i = protocol(self.transport)
        self.o = TMultiplexedProtocol(self.i, service) if service else self.i
        self.number = 0

    def call(self, method, *arguments, act=TMessageType.CALL):
        self.number += 1
        given, result = METHODS[method]
        self.o.writeMessageBegin(method, act, self.number)
        given(*arguments).write(self.o)
        self.o.writeMessageEnd()
        self.transport.flush()
        if act == TMessageType.ONEWAY:
            return self.transport.code, self.transport.read(1)
        name, kind, number = self.i.readMessageBegin()
        if kind == TMessageType.EXCEPTION:
            e = TApplicationException()
            e.read(self.i)
            self.i.readMessageEnd()
            raise e
        assert (kind, number) == (TMessageType.REPLY, self.number) and name.endswith(method)
        r = result()
        r.read(self.i)
        self.i.readMessageEnd()
        if getattr(r, "refused", None):
            raise r.refused
        return getattr(r, "success", None)

    def outcome(self, *a, **k):
        try:
            return self.call(*a, **k)
        except Refused as e:
            return "refused", e.why
        except TApplicationException as e:
            return e.type, e.message

def check(tell, post, port, trusted):
    """`post` sends one body over a connection that stays open, and gives the body of the answer."""
    os.environ["no_proxy"] = "localhost"
    for name, p, old, protocol in PROTOCOLS:
        calls = CALLS + [(None, act, method, n - 2, v) for n, (act, method, v, _) in enumerate(CASES)]
        calls += [(None, answer[0], method, n - 2, answer[1]) for n, (_, method, _, answer) in enumerate(CASES) if answer]
        calls.append((None, CALL, b"everything", 2**31 - 1, fields(False)))
        wrong = 0
        for _, act, method, number, v in calls:
            b = message(p, False, act, method, number, v, old=old)
            wrong += written(protocol, act, method, number, v) != b
            wrong += not same(read(protocol, b), (act, method, number, v, b""))
        tell(f"{name}: Apache's library writes our {len(calls)} messages, byte for byte, and reads them", not wrong, f"{wrong} differ")

    t = TMemoryBuffer()
    framed = TFramedTransport(t)
    for word in (b"ab", b"c"):
        framed.write(word)
    framed.flush()
    tell("its frames are ours", t.getvalue() == struct.pack(">I", 3) + b"abc")

    r, refused = random.Random(224), failed(7, b"the arguments aren't one whole struct")[1]
    for name, p, old, protocol in PROTOCOLS:
        wrong, size, count = 0, 0, 400
        for n in range(count):
            v = [(2, "struct", some(r, 4, "struct")[1])]
            b = written(protocol, CALL, b"ping", n, v)
            size += len(b)
            wrong += b != message(p, False, CALL, b"ping", n, v, old=old)
            wrong += post(b) != message(p, False, REPLY, b"ping", n, [])
            # One byte less is no whole call.
            wrong += post(b[:-1]) != message(p, False, EXCEPTION, b"ping", n, refused)
        tell(f"{name}: the server reads {count} random structs from Apache's library", not wrong, f"{size} bytes, {wrong} wrong")

    url, most = f"https://localhost:{port}/numbers", 2**63 - 1
    for name, _, _, protocol in PROTOCOLS:
        c = Client(url, trusted, protocol)
        wrong = []
        for expected, method, *arguments in (
                (None, "ping"),
                (42, "add", 2, 40),
                (-1, "add", most, -most - 1),
                (("refused", "the sum doesn't fit in 64 bits"), "add", most, 1),
                ((7, "an argument is missing or has another type"), "add", 2, None),
                (5, "largest", [-3, 5, 4]),
                (99999, "largest", list(range(100000))),
                (("refused", "there are no numbers"), "largest", []),
                ((1, "there is no such method"), "sub", 2, 40)):
            a = c.outcome(method, *arguments)
            if a != expected:
                wrong.append((method, a))
        a = c.outcome("ping", act=TMessageType.ONEWAY)
        if a != (200, b""):
            wrong.append(("one-way", a))
        tell(f"{name}: Apache's client calls every method over HTTPS", not wrong, wrong or "10 calls")
        a = Client(url, trusted, protocol, "Numbers").outcome("add", 2, 40)
        tell(f"{name}: a multiplexed call is refused in words", a == (1, "there is no such method"), a)

    def one(n):
        c = Client(url, trusted, PROTOCOLS[n % 3][3])
        return all(c.outcome("add", n, k) == n + k for k in range(5))
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        tell("eight of Apache's clients at once", all(pool.map(one, range(24))), "120 calls")
