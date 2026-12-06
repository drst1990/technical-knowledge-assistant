
from assistant.chunk import Chunk
import re


def chunk_document(
    document,
    chunk_size: int = 3,
    max_chars: int | None = None,
    overlap: int = 150,
) -> list[Chunk]:

    if not isinstance(chunk_size, int) or isinstance(chunk_size, bool) or chunk_size <= 0:
        raise ValueError("chunk_size must be a positive integer.")

    paragraphs = [
        paragraph.strip()
        for paragraph in document.content.split("\n\n")
        if paragraph.strip()
    ]

    if not paragraphs:
        return []

    # Legacy mode: group a specified number of paragraphs.
    if max_chars is None:
        return [
            Chunk(
                content="\n\n".join(paragraphs[i:i + chunk_size]),
                document_title=document.title,
                source=document.source,
            )
            for i in range(0, len(paragraphs), chunk_size)
        ]

    # Character-based mode.
    if not isinstance(max_chars, int) or isinstance(max_chars, bool) or max_chars <= 0:
        raise ValueError("max_chars must be a positive integer.")

    if not isinstance(overlap, int) or isinstance(overlap, bool):
        raise ValueError("overlap must be an integer.")

    if overlap < 0 or overlap >= max_chars:
        raise ValueError("overlap must be between 0 and max_chars.")

    text = "\n\n".join(paragraphs)
    words = list(re.finditer(r"\S+", text))

    chunks = []
    start_index = 0

    while start_index < len(words):
        start_position = words[start_index].start()
        max_end_position = start_position + max_chars

        end_index = start_index

        while (
            end_index + 1 < len(words)
            and words[end_index + 1].end() <= max_end_position
        ):
            end_index += 1

        chunk_content = text[
            start_position:words[end_index].end()
        ]

        chunks.append(
            Chunk(
                content=chunk_content,
                document_title=document.title,
                source=document.source,
            )
        )

        if end_index == len(words) - 1:
            break

        next_start_position = words[end_index].end() - overlap
        next_index = end_index + 1

        while (
            next_index < len(words)
            and words[next_index].start() < next_start_position
        ):
            next_index += 1

        start_index = next_index

    return chunks
