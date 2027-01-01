<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# protobuf

Protobuf's wire format (https://protobuf.dev/programming-guides/encoding/): a reader that walks a message's fields within its bounds, and a writer that puts them into a buffer it never overruns.

The reader refuses what a conforming parser must: a varint longer than 10 bytes or past 64 bits, a field number of 0 or past 2^29 - 1, a length-delimited field past the end of its message, a truncated fixed-width field, and wire types 6 and 7. Groups (wire types 3 and 4) are refused too: proto3 has none, and nothing here uses them. It does not refuse fields it doesn't know: the caller skips them, as protobuf asks.

- Package: <https://segments.rs/s/protobuf>
- Specs: [Protocol Buffers](https://qed.re/vendor/#google-protobuf), [RFC 3629](https://qed.re/rfc/#3629)
- Targets: `//protobuf:protobuf`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add protobuf
```

## See also

- [protobuf_json](https://segments.rs/s/protobuf_json) — the Protocol Buffers JSON format, by a schema
- [protobuf_text](https://segments.rs/s/protobuf_text) — the Protocol Buffers text format, read, written and edited
- [any_pb](https://segments.rs/s/any_pb) — protobuf's Any, a message of any type
- [protobuf_describe](https://segments.rs/s/protobuf_describe) — what a Protocol Buffers schema holds
- [protobuf_known](https://segments.rs/s/protobuf_known) — times, spans and Any in Protocol Buffers
- [time_zones_pb](https://segments.rs/s/time_zones_pb) — the messages of the time zone database
- [duration_pb](https://segments.rs/s/duration_pb) — protobuf's Duration, a span of time
- [empty_pb](https://segments.rs/s/empty_pb) — protobuf's Empty, a message with nothing in it
- [field_mask_pb](https://segments.rs/s/field_mask_pb) — protobuf's FieldMask, a choice of fields
- [google_api_distribution_pb](https://segments.rs/s/google_api_distribution_pb) — Google's Distribution, a histogram of measurements
- [google_api_metric_pb](https://segments.rs/s/google_api_metric_pb) — Google's metrics and their descriptions
- [google_iam_v1_policy_pb](https://segments.rs/s/google_iam_v1_policy_pb) — Google Cloud's access policies (IAM)
