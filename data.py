from pathlib import Path

def strip_gutenberg(text):

    # index where the marker begins (or -1 if missing)
    start = text.find("*** START OF THE PROJECT GUTENBERG EBOOK")     
    if start == -1:
        raise ValueError("START marker not found")
    
    # jump to the beginning of the NEXT line   
    start = text.find("\n", start) + 1      
    
    # index where the end marker begins
    end = text.find("*** END OF THE PROJECT GUTENBERG EBOOK")            
    if end == -1:
        raise ValueError("END marker not found")
    
    # everything between the two markers
    body = text[start:end]                

    return body.strip()              

def encode(s, stoi):
    result = []
    for c in s:
        result.append(stoi[c])
    return result

def decode(ids, itos):
    result = []
    for i in ids:
        result.append(itos[i])
    return "".join(result)

if __name__ == "__main__":
    books = []                                   # cleaned text of each book
    for path in sorted(Path("data/raw").glob("*.txt")):
        raw = path.read_text(encoding="utf-8")   # file contents as one string
        clean = strip_gutenberg(raw)
        books.append(clean)
        print(path.name, len(raw), len(clean))             

    corpus = "\n\n".join(books)                  # glue books with blank lines between
    Path("data/corpus.txt").write_text(corpus, encoding="utf-8")
    print("total characters:", len(corpus))
    print("size (MB):", round(len(corpus) / 1e6, 2))

    chars = sorted(set(corpus))     # every unique character, sorted
    vocab_size = len(chars)

    stoi = {ch: i for i, ch in enumerate(chars)}    # character → integer
    itos = {i: ch for i, ch in enumerate(chars)}    # integer → character

    print("vocab size:", vocab_size)
    print(repr("".join(chars)))
    assert decode(encode("Know thyself.", stoi), itos) == "Know thyself."
    print("round trip OK")
