class MockEmbeddingModel:
    def __init__(self, query_embedding):
        self.query_embedding = query_embedding

    def get_embedding(self, text):
        return self.query_embedding
      