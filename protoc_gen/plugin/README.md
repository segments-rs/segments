<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# protoc_gen_rattle

protoc-gen-rattle: reads protoc's CodeGeneratorRequest from fd 0 and writes the CodeGeneratorResponse that `//protoc_gen` makes to fd 1.

Its only system calls are `read` and `write`, and it never panics.

- Package: <https://segments.rs/s/protoc_gen_rattle>
- Targets: `//protoc_gen/plugin:protoc_gen_rattle`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/protoc_gen_rattle).

## See also

- [protoc_gen](https://segments.rs/s/protoc_gen) — a protoc code generator
- [protobuf_source](https://segments.rs/s/protobuf_source) — a compiler for .proto files, as protoc
- [google_rpc_code_pb](https://segments.rs/s/google_rpc_code_pb) — gRPC's status codes, as Google's files have them
- [proto_files](https://segments.rs/s/proto_files) — schemas from .proto files on disk
- [args](https://segments.rs/s/args) — command-line argument parsing
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [empty_pb](https://segments.rs/s/empty_pb) — protobuf's Empty, a message with nothing in it
- [google_api_httpbody_pb](https://segments.rs/s/google_api_httpbody_pb) — Google's HttpBody, a response that is no message
- [google_rpc_error_details_pb](https://segments.rs/s/google_rpc_error_details_pb) — Google's error details, such as RetryInfo
- [google_rpc_status_pb](https://segments.rs/s/google_rpc_status_pb) — Google's Status, an error with details
- [health_pb](https://segments.rs/s/health_pb) — gRPC health checking messages
- [protobuf_describe](https://segments.rs/s/protobuf_describe) — what a Protocol Buffers schema holds
