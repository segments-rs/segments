<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# grpc

gRPC over HTTP/2 (https://github.com/grpc/grpc/blob/master/doc/PROTOCOL-HTTP2.md), sans IO: it checks a call's request headers, splits the length-prefixed messages of its body, and writes the response's headers and trailers.

Only the identity encoding: a call asking for another is answered UNIMPLEMENTED, with `grpc-accept-encoding: identity`, as the protocol asks.

- Package: <https://segments.rs/s/grpc>
- Specs: [gRPC](https://qed.re/vendor/#grpc), [RFC 9113](https://qed.re/rfc/#9113)
- Targets: `//grpc:grpc`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add grpc
```

## See also

- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [grpc_call](https://segments.rs/s/grpc_call) — gRPC calls of all four kinds for clients
- [grpc_client](https://segments.rs/s/grpc_client) — unary gRPC calls for clients
- [grpc_reflection](https://segments.rs/s/grpc_reflection) — server reflection, so that grpcurl needs no .proto file
- [grpc_reflection_client](https://segments.rs/s/grpc_reflection_client) — asks a gRPC server for its schema
- [grpc_web](https://segments.rs/s/grpc_web) — gRPC-Web, for pages in a browser
- [reflection_pb](https://segments.rs/s/reflection_pb) — gRPC server reflection messages
- [reflection_v1alpha_pb](https://segments.rs/s/reflection_v1alpha_pb) — gRPC server reflection messages, older name
- [health_pb](https://segments.rs/s/health_pb) — gRPC health checking messages
- [status_pb](https://segments.rs/s/status_pb) — the server status service's messages
- [regex_pb](https://segments.rs/s/regex_pb) — a regex through protobuf, as an AST or source bytes
- [time_zones_pb](https://segments.rs/s/time_zones_pb) — the messages of the time zone database
