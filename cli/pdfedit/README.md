<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pdfedit

`pdfedit`: shows which fields the form of a PDF file has, fills them in, puts notes on pages, and makes new files from text.

`pdfedit fields form.pdf` lists each field, what is in it, and what it can be filled in with. `pdfedit fill --set agree=yes form.pdf` writes `form-filled.pdf`. `pdfedit note --page 2 --at 100,700 --text 'Check this' form.pdf` writes `form-noted.pdf`.

- Package: <https://segments.rs/s/pdfedit>
- Targets: `//cli/pdfedit:pdfedit`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/pdfedit).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [fill](https://segments.rs/s/fill) — fills in the boxes, buttons, text and lists of a PDF form
- [font](https://segments.rs/s/font) — reads TrueType fonts, and puts their letters into PDF files
- [look](https://segments.rs/s/look) — draws text in a box of a PDF page
- [note](https://segments.rs/s/note) — puts a note on a page of a PDF file
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
