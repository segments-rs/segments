<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->

# mailsend: writes a mail, signs it with DKIM, and hands it to a mail server

```sh
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out dkim.pem
mailsend --dkim-record --dkim-key dkim.pem --dkim-selector mail2026 --dkim-domain example.com >> example.com.zone
echo 'Dinner at eight?' | mailsend --from 'Olena <olena@example.com>' --to bob@example.net --subject Dinner \
    --dkim-key dkim.pem --dkim-selector mail2026 --server smtp.example.com --user olena --password-file password
```

`mailsend --help` has all options. To see what it would send, add `--print`: then it sends nothing.

- **The server** is one that takes mail from its own users, or a relay of yours. mailsend doesn't look up the recipients' own servers.
- **TLS** is version 1.3, with a certificate for the server's name from a root that the system trusts, or from one in `--roots`. A server without
  STARTTLS gets no mail, unless you say `--tls none`. A password is never sent without TLS.
- **All recipients or none.** If the server refuses one of them, it doesn't get the message.
- **A file with a whole message** goes with `--raw`, for example one with several parts or with `List-Unsubscribe`, which is then signed too. A `Bcc` in
  it is refused, since all would see it.
- **Keys** are RSA with 2,048 to 4,096 bits, or Ed25519 (RFC 8463), in PEM or DER, without a password. Many receivers still don't check Ed25519, so RSA is
  the safe choice.

It exits with 0 if the server took the mail, with 1 if something failed, and with 2 if the command line is wrong.

## What else the domain needs

DKIM alone doesn't say what to do with a mail that has no signature. Two more records do, and the first names the servers that may send for the domain:

```
example.com.         IN TXT "v=spf1 mx -all"
_dmarc.example.com.  IN TXT "v=DMARC1; p=none; rua=mailto:dmarc@example.com"
```

`p=none` only asks for reports. Once they show no mail of yours without a signature, change it to `quarantine` or `reject`.

## What is proved, and what is tested

- `//mail/dkim`: the field that it adds is the one that RFC 6376 asks for, byte by byte: the relaxed forms, the hash of the body, the choice of fields, and
  what is signed. For RSA, the signature is right for that text. For Ed25519, that is tested, not proved.
- `//mail/compose`: the message is the one that its spec describes, and every line of its header is one that the spec has. Nothing in a name, an address or the
  subject adds another.
- `mailsend`: which system calls it can make, and that it never panics. `tools/mail/mailsend.py` tries the rest, against a server that also breaks the rules.
