import pytest

from assistant.similarity import cosine_similarity
def test_cosine_similarity_identical_vectors():
    vector_a = [1, 2]
    vector_b = [1, 2]
    assert cosine_similarity(vector_a, vector_b) == pytest.approx(1.0)

def test_cosine_similarity_orthogonal_vectors():
    vector_a = [1, 0]
    vector_b = [0, 1]
    assert cosine_similarity(vector_a, vector_b) == pytest.approx(0.0)

def test_cosine_similarity_opposite_vectors():
    vector_a = [1, 0]
    vector_b = [-1, 0]
    assert cosine_similarity(vector_a, vector_b) == pytest.approx(-1.0)

def test_cosine_similarity_different_length_vectors():
    vector_a = [1, 2]
    vector_b = [1, 2, 3]
    with pytest.raises(ValueError):
        cosine_similarity(vector_a, vector_b)

def test_cosine_similarity_empty_vector():
    vector_a = []
    vector_b = [1, 2]
    with pytest.raises(ValueError):
        cosine_similarity(vector_a, vector_b)
def test_cosine_similarity_zero_vector():
    vector_a = [0, 0]
    vector_b = [1, 2]
    with pytest.raises(ValueError):
        cosine_similarity(vector_a, vector_b)