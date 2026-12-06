# RegCite

Answers about the GDPR and the AI Act with verifiable citations, drawn only from the official EUR-Lex texts.

## Requirements

- Python 3.12
- An Anthropic API key, needed only for the features that call Claude
- Disk space for the embedding model, downloaded from Hugging Face on first use

## Installation

```powershell
git clone https://github.com/AndreaN-21/regcite.git
cd regcite
python -m venv .venv
.venv\Scripts\Activate.ps1        # macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt   # dependencies, tools, and the package in editable mode
```

Create a `.env` file in the project root:

```
ANTHROPIC_API_KEY=your-key
```

`.env` is excluded from git and must never be committed. Instead of a key, you can sign in with `ant auth login` (the Anthropic CLI): the SDK uses those credentials when `ANTHROPIC_API_KEY` is not set.

## Tests and quality

```powershell
pytest                 # offline: replays recorded responses, no cost
pytest -m live         # calls the real API and uses credits
ruff check .
mypy
```

## License

Code released under the [MIT](LICENSE) license.