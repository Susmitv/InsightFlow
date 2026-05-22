import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
# lightweight embedding model for local search
model = SentenceTransformer("all-MiniLM-L6-v2")
def splittext(text, size=250):
    chunks = []
    for i in range(0, len(text), size):
        part = text[i:i + size]
        chunks.append(part)

    return chunks


def search(text, query):
    chunks = splittext(text)
    if len(chunks) == 0:
        return []
    embed = model.encode(chunks)
    dim = embed.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embed))
    queryembed = model.encode([query])
    distance, result = index.search(np.array(queryembed),3)
    similar = []
    for i in result[0]:
        if i < len(chunks):
            similar.append(chunks[i])

    return similar