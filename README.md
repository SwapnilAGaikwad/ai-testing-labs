# AI testing labs

Code for "AI testing with Python: full guide". Needs Python 3.11 or newer.

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    pytest -m "not live"             # no API key needed

For the live tests, copy `.env.example` to `.env`, add a Groq key, then run `pytest -m live`.
Run every command from this folder.
