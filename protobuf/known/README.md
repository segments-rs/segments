<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# protobuf_known

Protobuf's well-known types Timestamp, Duration and Any: makes them, reads them, and says whether they are valid.

The messages themselves are in the crates `timestamp_pb`, `duration_pb` and `any_pb`, which protoc-gen-rattle wrote. The functions here take fields rather than messages, so they serve an owned message and a view alike. A time is in nanoseconds since 1970, as an `i64`, which reaches from the year 1677 to 2262.

- Package: <https://segments.rs/s/protobuf_known>
- Targets: `//protobuf/known:protobuf_known`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add protobuf_known
```

## See also

- [any_pb](https://segments.rs/s/any_pb) — protobuf's Any, a message of any type
- [duration_pb](https://segments.rs/s/duration_pb) — protobuf's Duration, a span of time
- [timestamp_pb](https://segments.rs/s/timestamp_pb) — protobuf's Timestamp, a point in time
- [protobuf_datetime](https://segments.rs/s/protobuf_datetime) — google.type.DateTime with its offset or time zone, to and from a Timestamp
- [time_zones_pb](https://segments.rs/s/time_zones_pb) — the messages of the time zone database
- [empty_pb](https://segments.rs/s/empty_pb) — protobuf's Empty, a message with nothing in it
- [field_mask_pb](https://segments.rs/s/field_mask_pb) — protobuf's FieldMask, a choice of fields
- [google_type_datetime_pb](https://segments.rs/s/google_type_datetime_pb) — Google's DateTime, with a time zone
- [google_type_interval_pb](https://segments.rs/s/google_type_interval_pb) — Google's Interval, between two times
- [google_type_timeofday_pb](https://segments.rs/s/google_type_timeofday_pb) — Google's TimeOfDay
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [struct_pb](https://segments.rs/s/struct_pb) — protobuf's Struct and Value, data as in JSON
