from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

embed = DefaultEmbeddingFunction()


def cosine_similarity(a, b) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    length_a = sum(x * x for x in a) ** 0.5
    length_b = sum(y * y for y in b) ** 0.5
    return dot / (length_a * length_b)


question = "Can I send the earbuds back?"
sentences = [
    "Earphones can be returned within 7 days.",
    "This product cannot be returned for hygiene reasons.",
    "A pack of organic almonds.",
]

q, *others = embed([question, *sentences])
print("Vector size:", len(q))
for sentence, vector in zip(sentences, others):
    similarity = cosine_similarity(q, vector)
    print(f"similarity={similarity:.3f}  distance={1 - similarity:.3f}  {sentence}")