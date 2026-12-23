import re
from nltk import FreqDist, word_tokenize, edit_distance
from nltk.corpus import brown
from nltk.tokenize.treebank import TreebankWordDetokenizer
from textblob import TextBlob


import nltk
for resource in ("brown", "punkt_tab"):
    nltk.download(resource, quiet=True)

words = [w.lower() for w in brown.words() if w.isalpha()]
freq = FreqDist(words)
vocab = {w for w, c in freq.items() if c >= 2}
latters = "abcdefghijklmnopqrstuvwxyz"

def edits1(word):
    """All words that are 1 edit away (delete, swap, replace, insert)."""
    splits = [(word[:i], word[i:]) for i in range(len(word) + 1)]
    deletes = [L + R[1:] for L, R in splits if R]
    swaps = [L + R[1] + R[0] + R[2:] for L, R in splits if len(R) > 1]
    replaces = [L + c + R[1:] for L, R in splits if R for c in latters]
    inserts = [L + c + R for L, R in splits for c in latters]
    return set(deletes + swaps + replaces + inserts)

def edits2(word):
    return {e2 for e1 in edits1(word) for e2 in edits1(e1)}

def known(candidates):
    return {w for w in candidates if w in vocab}

def correct_word(word):
    """Return The Best Correction For One Word"""
    w = word.lower()
    if w in vocab:
        return word
    candidates = known(edits1(w)) or known(edits2(w)) or {w}
    best = min(candidates, key = lambda c: (edit_distance(w, c), -freq[c]))
    return best

def autocorrect(sentence):
    tokens = word_tokenize(sentence)
    fixed = [correct_word(t) if re.fullmatch(r"[A-Za-z]+", t) else t for t in tokens]
    return TreebankWordDetokenizer().detokenize(fixed)

def textblob_correct(sentence):
    return str(TextBlob(sentence).correct())

def evaluate():
    tests = {
        "speling": "spelling", "korrect": "correct", "wrold": "world",
        "recieve": "receive", "beautifull": "beautiful", "freind": "friend",
        "definately": "definitely", "enviroment": "environment",
        "comming": "coming", "adress": "address", "becuase": "because",
        "wich": "which", "tommorow": "tomorrow", "goverment": "government",
    }
    mine = blob =0
    print(f"{'Typo':<14}{'Expected':<14}{'Mine':<14}{'TextBlob':<14}")
    for typo, right in tests.items():
        m = correct_word(typo)
        b = textblob_correct(typo)
        mine += m == right
        blob += b == right
        print(f"{typo:<14}{right:<14}{m:<14}{b:<14}")
    n = len(tests)
    print(f"My method accuracy : {mine}/{n} = {mine / n:.0%}")
    print(f"TextBlob accuracy  : {blob}/{n} = {blob / n:.0%}")


if __name__=="__main__":
    samples = [
        "I have a speling mistake in this sentense.",
        "Tommorow I will recieve the adress of my freind.",
        "The goverment is comming to the enviroment meeting.",
    ]
    for s in samples:
        print("Input     :", s)
        print("Mine      :", autocorrect(s))
        print("TextBlob  :", textblob_correct(s))
        print()
    evaluate()