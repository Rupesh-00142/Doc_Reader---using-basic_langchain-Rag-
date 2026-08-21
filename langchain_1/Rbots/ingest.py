from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    UnstructuredExcelLoader,
    UnstructuredPowerPointLoader,
    TextLoader,
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS

# PATHS

DATA_DIR = Path("data")
FAISS_DIR = "faiss_index"

# CHECK DATA FOLDER

if not DATA_DIR.exists():
    raise FileNotFoundError(
        f"Data folder not found: {DATA_DIR.resolve()}"
    )


print("=" * 60)
print("        OFFLINE DATA INDEXING - SANIMA")
print("=" * 60)
print(f"Data folder: {DATA_DIR.resolve()}")

# LOAD DOCUMENTS

docs = []


# ---------- PDF ----------
for file in DATA_DIR.rglob("*.pdf"):
    print(f"[PDF]  {file}")

    try:
        loader = PyPDFLoader(str(file))
        docs.extend(loader.load())
    except Exception as e:
        print(f"[ERROR] PDF: {file}")
        print(e)


# ---------- DOCX ----------
for file in DATA_DIR.rglob("*.docx"):
    print(f"[DOCX] {file}")

    try:
        loader = Docx2txtLoader(str(file))
        docs.extend(loader.load())
    except Exception as e:
        print(f"[ERROR] DOCX: {file}")
        print(e)


# ---------- XLSX ----------
for file in DATA_DIR.rglob("*.xlsx"):
    print(f"[XLSX] {file}")

    try:
        loader = UnstructuredExcelLoader(str(file))
        docs.extend(loader.load())
    except Exception as e:
        print(f"[ERROR] XLSX: {file}")
        print(e)


# ---------- PPTX ----------
for file in DATA_DIR.rglob("*.pptx"):
    print(f"[PPTX] {file}")

    try:
        loader = UnstructuredPowerPointLoader(str(file))
        docs.extend(loader.load())
    except Exception as e:
        print(f"[ERROR] PPTX: {file}")
        print(e)


# ---------- PPT ----------
for file in DATA_DIR.rglob("*.ppt"):
    print(f"[PPT]  {file}")

    try:
        loader = UnstructuredPowerPointLoader(str(file))
        docs.extend(loader.load())
    except Exception as e:
        print(f"[ERROR] PPT: {file}")
        print(e)


# ---------- TXT ----------
for file in DATA_DIR.rglob("*.txt"):
    print(f"[TXT]  {file}")

    try:
        loader = TextLoader(
            str(file),
            encoding="utf-8"
        )
        docs.extend(loader.load())
    except UnicodeDecodeError:
        print(f"[WARNING] UTF-8 failed, retrying: {file}")

        try:
            loader = TextLoader(
                str(file),
                encoding="latin-1"
            )
            docs.extend(loader.load())
        except Exception as e:
            print(f"[ERROR] TXT: {file}")
            print(e)

    except Exception as e:
        print(f"[ERROR] TXT: {file}")
        print(e)

# CHECK LOADED DOCUMENTS

print()
print(f"Documents loaded: {len(docs)}")

if not docs:
    raise RuntimeError(
        "No documents found in the data folder."
    )

# TEXT CHUNKING

splitter = RecursiveCharacterTextSplitter(
    chunk_size=600,
    chunk_overlap=80
)

chunks = splitter.split_documents(docs)

print(f"Chunks created: {len(chunks)}")


if not chunks:
    raise RuntimeError(
        "No chunks were created from the loaded documents."
    )

# OLLAMA EMBEDDINGS

print()
print("Creating embeddings using Ollama...")
print("Model: nomic-embed-text")

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# FAISS VECTOR DATABASE

print("Building FAISS vector database...")

db = FAISS.from_documents(
    chunks,
    embeddings
)

# SAVE DATABASE

db.save_local(FAISS_DIR)

print()
print("=" * 60)
print(" Offline data indexing completed")
print("=" * 60)
print(f"FAISS index saved at: {Path(FAISS_DIR).resolve()}")
print(f"Documents: {len(docs)}")
print(f"Chunks:    {len(chunks)}")
print("=" * 60)