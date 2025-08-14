from __future__ import annotations
from typing import Dict, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class IssueSimilarity:
    def __init__(self, issue_docs: Dict[str, str]):
        self.labels = list(issue_docs.keys())
        docs = [issue_docs[k] for k in self.labels]
        # 1–2 grams helps short queries; english stopwords reduce noise
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
        self.matrix = self.vectorizer.fit_transform(docs)

    def best_match(self, query: str) -> Tuple[str, float]:
        qv = self.vectorizer.transform([query])
        sims = cosine_similarity(qv, self.matrix)[0]
        idx = int(sims.argmax())
        return self.labels[idx], float(sims[idx])
