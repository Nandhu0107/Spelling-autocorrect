# Spelling Autocorrect

An edit-distance spelling corrector built on the NLTK Brown corpus and compared with TextBlob.

## Method

1. Build a vocabulary from Brown corpus words that appear at least twice.
2. Generate candidates one or two edits away: deletions, swaps, replacements, and insertions.
3. Choose the candidate with the lowest edit distance, breaking ties by word frequency.

## Getting Started

```bash
git clone https://github.com/Nandhu0107/spelling-autocorrect.git
cd spelling-autocorrect
python -m venv .venv
```

Activate the environment with `.venv\Scripts\activate` on Windows or `source .venv/bin/activate` on macOS and Linux, then:

```bash
pip install -r requirements.txt
python autocorrect.py
```

The NLTK resources are downloaded on first run. The script corrects three sample sentences, then reports accuracy for both methods on 14 common misspellings.

## Limitations

Words are corrected one at a time without sentence context, so a valid word used wrongly is not detected.

## Author

**Nandhagopal Rajasekaran** | [GitHub](https://github.com/Nandhu0107) | [LinkedIn](https://www.linkedin.com/in/nandhagopal-r-/)
