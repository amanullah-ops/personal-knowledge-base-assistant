import nltk


def chunk_text(text, chunk_size, overlap):
    words = text.split()
    chunks = []

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than 0")
    if overlap < 0:
        raise ValueError("Overlap cannot be negative")
    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than Chunk size")

    step_size = chunk_size - overlap

    for i in range(0, len(words), step_size):
        end = i + chunk_size
        chunk = " ".join(words[i:end])
        chunks.append(chunk)
        if end >= len(words):
            break

    return chunks


from nltk.tokenize import sent_tokenize

def chunk_text_by_sentence(text, chunk_size, overlap):

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than 0")
    if overlap < 0:
        raise ValueError("Overlap cannot be negative")
    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than Chunk size")

    sentences = sent_tokenize(text)
    chunks = []
    current_chunk = []
    current_word_count = 0

    for sentence in sentences:
        sentence_word_count = len(sentence.split())
        if current_word_count + sentence_word_count > chunk_size:
            chunks.append(" ".join(current_chunk))

            overlap_sentences = []
            overlap_word_count = 0

            if overlap > 0:
                for overlap_sentence in reversed(current_chunk):
                    sentence_words = len(overlap_sentence.split())

                    overlap_sentences.insert(0, overlap_sentence)
                    overlap_word_count += sentence_words

                    if overlap_word_count >= overlap:
                        break

            current_chunk = overlap_sentences
            current_word_count = overlap_word_count

        current_chunk.append(sentence)
        current_word_count += sentence_word_count

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks

text = """
Artificial intelligence is transforming modern industries.
Machine learning enables systems to learn patterns from data.
Deep learning uses neural networks with multiple layers.
These networks can learn complex patterns from data.
Natural language processing helps computers understand human language.
"""

chunks = chunk_text_by_sentence(text, chunk_size=15, overlap=5)

for i, chunk in enumerate(chunks, 1):
    print(f"Chunk {i}:")
    print(chunk)
    print("Word count:", len(chunk.split()))
    print("-" * 40)