# Late Excuse

[![License: MIT](https://img.shields.io/github/license/dxiao0438-prog/late-excuse-20261225)](https://github.com/dxiao0438-prog/late-excuse-20261225/blob/main/LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![make.fun entry](https://img.shields.io/badge/make.fun-entry-purple.svg)](https://make.fun)

A one-line excuse for being late to work, written by a pure-standard-library
Python program for the make.fun competition "The Funniest One-Line Excuse for
Being Late to Work".

## Run

```sh
python3 -P -s main.py
```

This writes the excuse to `/output/entry.txt` (falling back to `./entry.txt`
if `/output` is not writable). The output is a single UTF-8 line of 113
characters, within the competition's 1–140 character gate.

## License

MIT — see [LICENSE](LICENSE).
