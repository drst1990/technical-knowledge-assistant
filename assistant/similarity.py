def cosine_similarity(vector_a: list[float], vector_b: list[float]) -> float:
    """Calculates the cosine similarity between two vectors."""
    if not vector_a or not vector_b or len(vector_a) != len(vector_b):
        raise ValueError("One or both vectors are empty or have different lengths, cannot compute cosine similarity.")
    magnitude1 = sum(a ** 2 for a in vector_a) ** 0.5
    magnitude2 = sum(b ** 2 for b in vector_b) ** 0.5
    if magnitude1 == 0 or magnitude2 == 0: 
        raise ValueError("One or both vectors are zero vectors, cannot compute cosine similarity.")
    dot_product = sum(a * b for a, b in zip(vector_a, vector_b))

    return dot_product / (magnitude1 * magnitude2)