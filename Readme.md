# app run
$ python -m venv .venv
$ source .venv/bin/activate
$ pip install -r requirements.txt
$ fastapi dev main.py

# Put a stable JWT signing key in .env (generate it once, then keep it private)
# SECRET_KEY=<output of: openssl rand -hex 32>

The app loads `.env` at startup. Keep the key private and do not commit `.env`.
Configured keys must be at least 32 bytes long. If unset, the app generates a
temporary key, so tokens signed with it stop working after a restart.