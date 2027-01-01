<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# protobuf_text

Protobuf's text format (https://protobuf.dev/reference/protobuf/textformat-spec/), read and written by a schema.

The schema is what `protoc --include_imports --descriptor_set_out=FILE` writes, for proto2, proto3 and the editions up to 2026. `read` turns a text into the bytes of the message, which the types that `protoc-gen-rattle` writes can decode, and `write` turns such bytes into a text: [Four examples](https://segments.rs/learn/text-format) show it in use. `edit` changes a text and keeps its comments, order and layout.

- Package: <https://segments.rs/s/protobuf_text>
- Specs: [Protocol Buffers](https://qed.re/vendor/#google-protobuf)
- Targets: `//protobuf/text:protobuf_text`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add protobuf_text
```

## See also

- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [protobuf_json](https://segments.rs/s/protobuf_json) — the Protocol Buffers JSON format, by a schema
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [protobuf_describe](https://segments.rs/s/protobuf_describe) — what a Protocol Buffers schema holds
- [google_type_expr_pb](https://segments.rs/s/google_type_expr_pb) — Google's Expr, a condition in CEL
- [google_type_localized_text_pb](https://segments.rs/s/google_type_localized_text_pb) — Google's LocalizedText
- [any_pb](https://segments.rs/s/any_pb) — protobuf's Any, a message of any type
- [duration_pb](https://segments.rs/s/duration_pb) — protobuf's Duration, a span of time
- [empty_pb](https://segments.rs/s/empty_pb) — protobuf's Empty, a message with nothing in it
- [field_mask_pb](https://segments.rs/s/field_mask_pb) — protobuf's FieldMask, a choice of fields
- [google_api_distribution_pb](https://segments.rs/s/google_api_distribution_pb) — Google's Distribution, a histogram of measurements
- [google_api_metric_pb](https://segments.rs/s/google_api_metric_pb) — Google's metrics and their descriptions
