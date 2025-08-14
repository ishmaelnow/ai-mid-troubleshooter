import spacy

# Load English model once
try:
    _nlp = spacy.load("en_core_web_sm")
except OSError as e:
    raise RuntimeError(
        "SpaCy model 'en_core_web_sm' not found. Run: python -m spacy download en_core_web_sm"
    ) from e

def recognize_entities(text: str):
    """Return [(entity_text, entity_label)] from input text."""
    doc = _nlp(text)
    return [(ent.text, ent.label_) for ent in doc.ents]

if __name__ == "__main__":
    sample = "Apple is opening a new office in Austin on September 1, 2025."
    for ent_text, ent_label in recognize_entities(sample):
        print(ent_text, "->", ent_label)
