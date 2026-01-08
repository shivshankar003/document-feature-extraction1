import spacy
import re
from collections import Counter

nlp = spacy.load("en_core_web_sm")

def extract_features(text: str):
    doc = nlp(text)

    words = re.findall(r"\b[a-zA-Z]{4,}\b", text.lower())
    keywords = [w for w, _ in Counter(words).most_common(10)]

    entities = [(ent.text, ent.label_) for ent in doc.ents]

    summary = " ".join(sent.text for sent in list(doc.sents)[:3])

    return keywords, entities, summary
