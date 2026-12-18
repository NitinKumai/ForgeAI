import re
from collections import Counter
STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by",
    "for", "from", "has", "he", "in", "is", "it",
    "its", "of", "on", "or", "that", "the", "to",
    "was", "were", "will", "with", "this", "these",
    "those", "what", "when", "where", "which", "who",
    "how", "can", "could", "should", "would", "about"
}
def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()
def tokenize(text: str) -> list[str]:
    normalized = normalize_text(text)
    words = re.findall(r"[a-zA-Z0-9]+", normalized)
    return [
        word for word in words
        if word not in STOP_WORDS and len(word) > 2
    ]
def unique_keywords(text: str) -> list[str]:
    return sorted(set(tokenize(text)))
def word_frequency(text: str) -> Counter:
    return Counter(tokenize(text))
def keyword_overlap(first_text: str, second_text: str) -> float:
    first_words = set(tokenize(first_text))
    second_words = set(tokenize(second_text))
    if not first_words or not second_words:
        return 0.0
    intersection = first_words.intersection(second_words)
    union = first_words.union(second_words)
    return len(intersection) / len(union)
def split_into_sentences(text: str) -> list[str]:
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return [sentence.strip() for sentence in sentences if sentence.strip()]
def truncate_text(text: str, max_length: int = 500) -> str:
    if len(text) <= max_length:
        return text
    return text[:max_length].rstrip() + "..."
