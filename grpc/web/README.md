<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# grpc_web

gRPC-Web (https://github.com/grpc/grpc/blob/master/doc/PROTOCOL-WEB.md), sans IO: gRPC as a page in a browser can call it.

A browser shows a page no HTTP trailers, so a reply's status travels in the body, in a frame of its own after the messages, whose flag byte is 0x80. The rest is gRPC's: this crate says which requests are such calls, writes that frame, and turns the protocol's text form (`application/grpc-web-text`, base64) into bytes and back.

- Package: <https://segments.rs/s/grpc_web>
- Specs: [gRPC](https://qed.re/vendor/#grpc), [RFC 4648](https://qed.re/rfc/#4648)
- Targets: `//grpc/web:grpc_web`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add grpc_web
```

## See also

- [grpc](https://segments.rs/s/grpc) — gRPC over HTTP/2 for servers
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [grpc_call](https://segments.rs/s/grpc_call) — gRPC calls of all four kinds for clients
- [grpc_client](https://segments.rs/s/grpc_client) — unary gRPC calls for clients
- [grpc_reflection](https://segments.rs/s/grpc_reflection) — server reflection, so that grpcurl needs no .proto file
- [grpc_reflection_client](https://segments.rs/s/grpc_reflection_client) — asks a gRPC server for its schema
- [health_pb](https://segments.rs/s/health_pb) — gRPC health checking messages
- [reflection_pb](https://segments.rs/s/reflection_pb) — gRPC server reflection messages
- [reflection_v1alpha_pb](https://segments.rs/s/reflection_v1alpha_pb) — gRPC server reflection messages, older name
- [regex_pb](https://segments.rs/s/regex_pb) — a regex through protobuf, as an AST or source bytes
- [status_pb](https://segments.rs/s/status_pb) — the server status service's messages
- [time_zones_pb](https://segments.rs/s/time_zones_pb) — the messages of the time zone database
