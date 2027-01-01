<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# protobuf_source

A compiler for `.proto` files, which makes the same schema bytes as `protoc --include_imports --descriptor_set_out`.

It takes the whole language as protoc 36.2 has it: proto2, proto3 and the editions, with oneofs, maps, groups, extensions, custom options and their values, services, and imports. What it makes is a `FileDescriptorSet`, for `//protobuf/text`, `//protobuf/json` and all else that reads such schemas. `Sources` does no IO.

- Package: <https://segments.rs/s/protobuf_source>
- Targets: `//protobuf/source:protobuf_source`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add protobuf_source
```

## See also

- [proto_files](https://segments.rs/s/proto_files) — schemas from .proto files on disk
- [protoc_gen](https://segments.rs/s/protoc_gen) — a protoc code generator
- [protoc_gen_rattle](https://segments.rs/s/protoc_gen_rattle) — a protoc plugin
- [protobuf_describe](https://segments.rs/s/protobuf_describe) — what a Protocol Buffers schema holds
- [empty_pb](https://segments.rs/s/empty_pb) — protobuf's Empty, a message with nothing in it
- [protobuf_text](https://segments.rs/s/protobuf_text) — the Protocol Buffers text format, read, written and edited
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [any_pb](https://segments.rs/s/any_pb) — protobuf's Any, a message of any type
- [duration_pb](https://segments.rs/s/duration_pb) — protobuf's Duration, a span of time
- [field_mask_pb](https://segments.rs/s/field_mask_pb) — protobuf's FieldMask, a choice of fields
- [google_api_distribution_pb](https://segments.rs/s/google_api_distribution_pb) — Google's Distribution, a histogram of measurements
- [google_api_error_reason_pb](https://segments.rs/s/google_api_error_reason_pb) — Google's reasons for refused calls
