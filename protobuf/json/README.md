<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# protobuf_json

Protobuf's JSON format (https://protobuf.dev/programming-guides/json/), read and written by a schema.

The schema is one of the crate `protobuf_text`: what `protoc --include_imports --descriptor_set_out=FILE` writes. `read` turns JSON into the bytes of the message, which the types that `protoc-gen-rattle` writes can decode, and `write` turns such bytes into JSON. Google's web services take and give this format where they don't take gRPC.

- Package: <https://segments.rs/s/protobuf_json>
- Specs: [Protocol Buffers](https://qed.re/vendor/#google-protobuf), [RFC 3339](https://qed.re/rfc/#3339)
- Targets: `//protobuf/json:protobuf_json`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add protobuf_json
```

## See also

- [calendar_days](https://segments.rs/s/calendar_days) — leap years, and the day of the year
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [protobuf_text](https://segments.rs/s/protobuf_text) — the Protocol Buffers text format, read, written and edited
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [struct_pb](https://segments.rs/s/struct_pb) — protobuf's Struct and Value, data as in JSON
- [any_pb](https://segments.rs/s/any_pb) — protobuf's Any, a message of any type
- [duration_pb](https://segments.rs/s/duration_pb) — protobuf's Duration, a span of time
- [empty_pb](https://segments.rs/s/empty_pb) — protobuf's Empty, a message with nothing in it
- [field_mask_pb](https://segments.rs/s/field_mask_pb) — protobuf's FieldMask, a choice of fields
- [google_api_distribution_pb](https://segments.rs/s/google_api_distribution_pb) — Google's Distribution, a histogram of measurements
