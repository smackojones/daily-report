<h1 align="center">Daily Report</h1>

<p align="center">
  A Python script that sends a daily Discord DM with NHL games and moon-phase information.
</p>

## What it does

- Gets NHL games scheduled for the current date.
- Converts game times to the Europe/Berlin timezone.
- Calculates the moon phase and next full moon.
- Sends the report to a Discord user through a bot.

## Requirements

- Python 3.12 or newer
- Git Bash on Windows, or a Bash shell on Linux/macOS
- A Discord bot token
- The Discord ID of the user receiving the report

## Setup

Clone the repository and enter the project directory:

```bash
git clone <repository-url>
cd daily-report
```

Create and activate a virtual environment. On Windows with Git Bash:

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
```

On Linux or macOS:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Create a local environment file and add your Discord credentials:

```bash
cp .env.example .env
${EDITOR:-vi} .env
```

Before running from a Bash terminal, load the variables into that terminal:

```bash
set -a
. ./.env
set +a
```

Never commit `.env` or include it in a container image.

## Run

```bash
python main.py
```

The script prints the report and sends it as a Discord DM.

## Test

```bash
python -m unittest discover -s tests
```

## Container use

The container image should install dependencies with
`python -m pip install --no-cache-dir -r requirements.txt` and run
`python main.py`. Provide Discord credentials at container runtime instead of
copying `.env` into the image. For example, once an image named `daily-report`
has been built:

```bash
docker run --rm --env-file .env daily-report
```

For unattended deployments, configure the host scheduler to start the
container once per run.

## Project layout

```text
daily-report/
├── .env.example       # Names of required local configuration variables
├── .gitignore         # Files and folders Git should ignore
├── requirements.txt   # Pinned Python dependencies
├── main.py            # Builds and sends the daily report
├── hockey.py          # Fetches NHL schedule data
├── moon.py            # Calculates moon phases and full moons
├── discord_bot.py     # Sends Discord direct messages
└── tests/
    └── test_main.py   # Report-building unit tests
```

## Configuration

| Variable | Required | Description |
|---|---:|---|
| `DISCORD_TOKEN` | Yes | Bot token from the Discord Developer Portal |
| `DISCORD_USER_ID` | Yes | Numeric Discord user ID that receives the report |

The bot must be able to send direct messages to the configured user.

The `.venv/` directory and Python cache files are generated locally and should
not be committed.
