<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# protobuf_datetime

Google's message `google.type.DateTime`, with its offset or its time zone, to and from a Timestamp.

The message holds a date and a time as a clock on the wall shows them. Besides them it has an offset, or the name of a time zone, or neither. The crate `google_type_datetime_pb` has the message itself, and the zones come from `tz_data`.

- Package: <https://segments.rs/s/protobuf_datetime>
- Targets: `//protobuf/datetime:protobuf_datetime`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add protobuf_datetime
```

## See also

- [duration_pb](https://segments.rs/s/duration_pb) — protobuf's Duration, a span of time
- [timestamp_pb](https://segments.rs/s/timestamp_pb) — protobuf's Timestamp, a point in time
- [google_type_datetime_pb](https://segments.rs/s/google_type_datetime_pb) — Google's DateTime, with a time zone
- [protobuf_known](https://segments.rs/s/protobuf_known) — times, spans and Any in Protocol Buffers
- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [time_zone](https://segments.rs/s/time_zone) — local time and UTC, by a zone's table of changes
- [google_type_date_pb](https://segments.rs/s/google_type_date_pb) — Google's Date, without a time
- [google_type_interval_pb](https://segments.rs/s/google_type_interval_pb) — Google's Interval, between two times
- [google_type_timeofday_pb](https://segments.rs/s/google_type_timeofday_pb) — Google's TimeOfDay
- [google_type_calendar_period_pb](https://segments.rs/s/google_type_calendar_period_pb) — Google's calendar periods
- [google_type_color_pb](https://segments.rs/s/google_type_color_pb) — Google's Color
- [google_type_dayofweek_pb](https://segments.rs/s/google_type_dayofweek_pb) — Google's days of the week
