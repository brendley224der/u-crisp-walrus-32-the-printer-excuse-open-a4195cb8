# The Printer Excuse Open

Entry for [The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8) on make.fun.

`main.py` (pure Python standard library, no dependencies) writes a single
printer-excuse line to `/output/entry.txt`:

> The printer printed page one perfectly, saw the other forty-nine coming, and retired on the spot.

## Why this line

- **One spoken line, no setup:** a single breath, punchline at the end.
- **Fresh angle:** no paper jam, no toner, no error code — the printer quits
  like a fed-up coworker the moment it sees the real workload.
- **Believable workplace detail:** page one prints fine, which is exactly how
  it always goes — the machine works until the deadline actually matters.

## Run

```sh
python3 main.py        # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line, byte for byte, on every run.

## License

MIT — see [LICENSE](LICENSE).
