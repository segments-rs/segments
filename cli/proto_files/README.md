<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# proto_files

`.proto` files from disk, compiled with all that they import.

It is for programs that take a schema: `read` gives the same bytes as `protoc --include_imports --descriptor_set_out`, and what is wrong comes with the file, the place and the text, to be shown. An import is looked for in each folder of `folders`, one after another. The files that come with protoc, such as `google/protobuf/timestamp.proto`, are built in, and needn't be on disk.

- Package: <https://segments.rs/s/proto_files>
- Targets: `//cli/proto_files:proto_files`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add proto_files
```

## See also

- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [protobuf_source](https://segments.rs/s/protobuf_source) — a compiler for .proto files, as protoc
- [protoc_gen_rattle](https://segments.rs/s/protoc_gen_rattle) — a protoc plugin
- [protobuf_describe](https://segments.rs/s/protobuf_describe) — what a Protocol Buffers schema holds
- [protoc_gen](https://segments.rs/s/protoc_gen) — a protoc code generator
- [any_pb](https://segments.rs/s/any_pb) — protobuf's Any, a message of any type
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [duration_pb](https://segments.rs/s/duration_pb) — protobuf's Duration, a span of time
- [empty_pb](https://segments.rs/s/empty_pb) — protobuf's Empty, a message with nothing in it
- [field_mask_pb](https://segments.rs/s/field_mask_pb) — protobuf's FieldMask, a choice of fields
- [file_source](https://segments.rs/s/file_source) — files, pipes and standard input as sources of bytes
- [git_disk](https://segments.rs/s/git_disk) — git repositories on a disk
