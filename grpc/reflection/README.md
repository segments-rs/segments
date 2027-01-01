<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# grpc_reflection

gRPC server reflection (https://github.com/grpc/grpc/blob/master/doc/server-reflection.md), sans IO: tells a client which services a server has and what their messages look like, so that a tool such as grpcurl needs no `.proto` file.

The server gives the files that it wants to be seen, each a serialized FileDescriptorProto. `protoc-gen-rattle` writes one for each file, as `descriptor()`. A service whose file isn't given stays unseen.

- Package: <https://segments.rs/s/grpc_reflection>
- Specs: [gRPC](https://qed.re/vendor/#grpc)
- Targets: `//grpc/reflection:grpc_reflection`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add grpc_reflection
```

## See also

- [reflection_pb](https://segments.rs/s/reflection_pb) — gRPC server reflection messages
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [grpc](https://segments.rs/s/grpc) — gRPC over HTTP/2 for servers
- [grpc_call](https://segments.rs/s/grpc_call) — gRPC calls of all four kinds for clients
- [grpc_client](https://segments.rs/s/grpc_client) — unary gRPC calls for clients
- [grpc_reflection_client](https://segments.rs/s/grpc_reflection_client) — asks a gRPC server for its schema
- [grpc_web](https://segments.rs/s/grpc_web) — gRPC-Web, for pages in a browser
- [reflection_v1alpha_pb](https://segments.rs/s/reflection_v1alpha_pb) — gRPC server reflection messages, older name
- [health_pb](https://segments.rs/s/health_pb) — gRPC health checking messages
- [status_pb](https://segments.rs/s/status_pb) — the server status service's messages
- [regex_pb](https://segments.rs/s/regex_pb) — a regex through protobuf, as an AST or source bytes
- [time_zones_pb](https://segments.rs/s/time_zones_pb) — the messages of the time zone database
