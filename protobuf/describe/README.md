<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# protobuf_describe

What a schema holds: the services, methods, messages and enums of a FileDescriptorSet, found by name and written out as in a `.proto` file.

The set is what `protoc --descriptor_set_out=FILE --include_imports` writes, or what a server's reflection gives. `describe` writes types by their full names, so that each can be asked for next. It writes no comments, since a descriptor has none, and of the options only `deprecated`, `packed` and a field's default.

- Package: <https://segments.rs/s/protobuf_describe>
- Targets: `//protobuf/describe:protobuf_describe`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add protobuf_describe
```

## See also

- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [protobuf_text](https://segments.rs/s/protobuf_text) — the Protocol Buffers text format, read, written and edited
- [protobuf_source](https://segments.rs/s/protobuf_source) — a compiler for .proto files, as protoc
- [protoc_gen](https://segments.rs/s/protoc_gen) — a protoc code generator
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [any_pb](https://segments.rs/s/any_pb) — protobuf's Any, a message of any type
- [duration_pb](https://segments.rs/s/duration_pb) — protobuf's Duration, a span of time
- [empty_pb](https://segments.rs/s/empty_pb) — protobuf's Empty, a message with nothing in it
- [field_mask_pb](https://segments.rs/s/field_mask_pb) — protobuf's FieldMask, a choice of fields
- [google_api_distribution_pb](https://segments.rs/s/google_api_distribution_pb) — Google's Distribution, a histogram of measurements
- [google_api_metric_pb](https://segments.rs/s/google_api_metric_pb) — Google's metrics and their descriptions
- [google_cloud_location_locations_pb](https://segments.rs/s/google_cloud_location_locations_pb) — Google Cloud's locations
