<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# protoc_gen

protoc-gen-rattle's generator: reads protoc's CodeGeneratorRequest with `//protobuf`, and writes Rattle code for each `.proto` file to generate, in a CodeGeneratorResponse.

For each message it writes two types. The owned one holds its fields on the heap: `Vec<u8>` for strings and bytes, `Vec<T>` for repeated fields and maps (a list of entries), `Option<T>` for a sub-message or a proto3 `optional` field, an `enum` for each oneof, and `f32`/`f64` for float and double. It has `new`, `decode` (merging, as protobuf parsers do; unknown fields skipped), `from_bytes`, `encoded_len`, `encode` (in the order Go's deterministic marshal uses: fields outside oneofs by number, then each oneof's, and a map entry's key and value always) and `to_vec`.

- Package: <https://segments.rs/s/protoc_gen>
- Targets: `//protoc_gen:protoc_gen`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add protoc_gen
```

## See also

- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [protoc_gen_rattle](https://segments.rs/s/protoc_gen_rattle) — a protoc plugin
- [protobuf_source](https://segments.rs/s/protobuf_source) — a compiler for .proto files, as protoc
- [protobuf_describe](https://segments.rs/s/protobuf_describe) — what a Protocol Buffers schema holds
- [google_rpc_code_pb](https://segments.rs/s/google_rpc_code_pb) — gRPC's status codes, as Google's files have them
- [proto_files](https://segments.rs/s/proto_files) — schemas from .proto files on disk
- [protobuf_text](https://segments.rs/s/protobuf_text) — the Protocol Buffers text format, read, written and edited
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [any_pb](https://segments.rs/s/any_pb) — protobuf's Any, a message of any type
- [duration_pb](https://segments.rs/s/duration_pb) — protobuf's Duration, a span of time
- [empty_pb](https://segments.rs/s/empty_pb) — protobuf's Empty, a message with nothing in it
- [field_mask_pb](https://segments.rs/s/field_mask_pb) — protobuf's FieldMask, a choice of fields
