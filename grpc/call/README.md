<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# grpc_call

gRPC calls for a client (https://github.com/grpc/grpc/blob/master/doc/PROTOCOL-HTTP2.md), sans IO: one message or a stream of them in each direction, over an HTTP/2 connection that takes one call after another.

The four kinds of method differ only in how often `send` is called before `finish`, and how many messages `next` gives: After each step, `pump` writes what the server takes now, and the bytes in `out` have to be sent. What is read goes to `receive`, and then `next` says what it was, until there is no more of it. A call always ends with a `Status`.

- Package: <https://segments.rs/s/grpc_call>
- Specs: [gRPC](https://qed.re/vendor/#grpc), [RFC 7541](https://qed.re/rfc/#7541)
- Targets: `//grpc/call:grpc_call`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add grpc_call
```

## See also

- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [grpc](https://segments.rs/s/grpc) — gRPC over HTTP/2 for servers
- [http2_client](https://segments.rs/s/http2_client) — an HTTP/2 client connection (RFC 9113)
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [grpc_client](https://segments.rs/s/grpc_client) — unary gRPC calls for clients
- [grpc_reflection](https://segments.rs/s/grpc_reflection) — server reflection, so that grpcurl needs no .proto file
- [grpc_reflection_client](https://segments.rs/s/grpc_reflection_client) — asks a gRPC server for its schema
- [grpc_web](https://segments.rs/s/grpc_web) — gRPC-Web, for pages in a browser
- [health_pb](https://segments.rs/s/health_pb) — gRPC health checking messages
- [reflection_pb](https://segments.rs/s/reflection_pb) — gRPC server reflection messages
- [reflection_v1alpha_pb](https://segments.rs/s/reflection_v1alpha_pb) — gRPC server reflection messages, older name
