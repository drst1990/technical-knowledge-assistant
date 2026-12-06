from assistant.chunk import Chunk
def build_context(results: list[tuple[Chunk, float]]) -> str:
    context = ""
    for rank, (chunk, score) in enumerate(results, start=1):
        context +=f"Quelle {rank}\nÄhnlichkeitsscore: {score:.3f}\nTitel: {chunk.document_title}\nDatei: {chunk.source}\nInhalt: {chunk.content} .\n\n "
    return context