<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# grpc_client

One unary gRPC call over HTTP/2 (RFC 9113; https://github.com/grpc/grpc/blob/master/doc/PROTOCOL-HTTP2.md) for a client, sans IO.

`start` writes the connection preface, SETTINGS (no server push), the request's HEADERS on stream 1 and its one message in a DATA frame that ends the stream. `receive` takes the bytes the server sends, in any pieces, and says what to write back (acknowledgements of SETTINGS and PING) and when the call is done: then `status` is its grpc-status and `message` its one response message. The call keeps to fixed bounds: a request message fits one frame (16 KiB less its prefix), and the response's body fits the stream's first window (65,535 bytes), so this side never sends WINDOW_UPDATE.

- Package: <https://segments.rs/s/grpc_client>
- Specs: [RFC 7541](https://qed.re/rfc/#7541), [RFC 9113](https://qed.re/rfc/#9113), [gRPC](https://qed.re/vendor/#grpc)
- Targets: `//grpc/client:grpc_client`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add grpc_client
```

## See also

- [grpc](https://segments.rs/s/grpc) — gRPC over HTTP/2 for servers
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http2_client](https://segments.rs/s/http2_client) — an HTTP/2 client connection (RFC 9113)
- [grpc_call](https://segments.rs/s/grpc_call) — gRPC calls of all four kinds for clients
- [grpc_reflection](https://segments.rs/s/grpc_reflection) — server reflection, so that grpcurl needs no .proto file
- [grpc_reflection_client](https://segments.rs/s/grpc_reflection_client) — asks a gRPC server for its schema
- [grpc_web](https://segments.rs/s/grpc_web) — gRPC-Web, for pages in a browser
- [health_pb](https://segments.rs/s/health_pb) — gRPC health checking messages
- [reflection_pb](https://segments.rs/s/reflection_pb) — gRPC server reflection messages
- [reflection_v1alpha_pb](https://segments.rs/s/reflection_v1alpha_pb) — gRPC server reflection messages, older name
- [status_pb](https://segments.rs/s/status_pb) — the server status service's messages
- [regex_pb](https://segments.rs/s/regex_pb) — a regex through protobuf, as an AST or source bytes
