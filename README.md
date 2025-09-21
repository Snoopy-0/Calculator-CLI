# CLI Calculator with test coverage

A simple, command-line calculator with a REPL interface.

## Quickstart

```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
pytest                # run tests (coverage must be 100%)
python -m calculator  # start the REPL
