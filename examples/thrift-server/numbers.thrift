// SPDX-FileCopyrightText: 2026 Andrii Co.
// SPDX-License-Identifier: PolyForm-Small-Business-1.0.0

// The service of examples/thrift-server, for Thrift's own compiler, which makes a client from this file.

/** Why there is no result. */
exception Refused {
  1: string why
}

service Numbers {
  /** Says that the service is there. */
  void ping()

  /** The sum of two numbers. It is refused if it doesn't fit in 64 bits. */
  i64 add(1: i64 a, 2: i64 b) throws (1: Refused refused)

  /** The largest of the numbers. It is refused if there are none. */
  i64 largest(1: list<i64> numbers) throws (1: Refused refused)
}
