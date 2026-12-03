# Daily Report

A Python script that sends a Discord DM with today's NHL games and moon-phase
information. Game times and report dates use the `Europe/Berlin` timezone.

## Requirements

- Python 3.12 or newer
- Docker with the Compose plugin (for container use)
- A Discord bot token and the recipient's Discord user ID

## Run locally

Create and activate a virtual environment:

```bash
# Windows (Git Bash)
py -3.12 -m venv .venv
source .venv/Scripts/activate

# Linux/macOS
python3.12 -m venv .venv
source .venv/bin/activate
```

Install dependencies and configure credentials:

```bash
python -m pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` to set `DISCORD_TOKEN` and `DISCORD_USER_ID`, then load them into
your shell and run the report:

```bash
set -a
. ./.env
set +a
python main.py
```

Run the tests with:

```bash
python -m unittest discover -s tests
```

## Run with Docker Compose

Create `.env` as described above. Compose passes those values to the container
at runtime; the secrets are not built into the image.

```bash
docker compose build
docker compose run --rm daily-report
```