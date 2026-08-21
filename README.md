# 📚 Offline Data Indexing

A simple **offline document ingestion and vector database creation pipeline** built with Python, LangChain, Ollama Embeddings, and FAISS.

This project allows you to provide your own documents, automatically load and process them, split the content into smaller chunks, generate embeddings locally using Ollama, and create a **FAISS vector database** for use in RAG-based AI applications.

## 🚀 Features

* 📄 PDF file support
* 📝 DOCX file support
* 📊 XLSX file support
* 📽️ PPT/PPTX file support
* 📃 TXT file support
* ✂️ Automatic text chunking
* 🧠 Local embeddings using Ollama
* 🔎 FAISS vector database
* 📴 Offline/local data indexing
* 📁 Automatic FAISS index generation
* 🤖 Suitable for RAG and AI assistant projects

## 🧠 How It Works

```text
Your Documents
      ↓
    data/
      ↓
Document Loaders
      ↓
Text Extraction
      ↓
Text Chunking
      ↓
Ollama Embeddings
      ↓
FAISS Vector Database
      ↓
faiss_index/
```

The script scans the `data` folder recursively and loads supported documents automatically.

## 📂 Supported Files

The current source code supports:

| File Type | Loader                       |
| --------- | ---------------------------- |
| `.pdf`    | PyPDFLoader                  |
| `.docx`   | Docx2txtLoader               |
| `.xlsx`   | UnstructuredExcelLoader      |
| `.pptx`   | UnstructuredPowerPointLoader |
| `.ppt`    | UnstructuredPowerPointLoader |
| `.txt`    | TextLoader                   |

The implementation explicitly searches the `data` directory for these file extensions.

## 📁 Project Structure

```text
project/
│
├── data/
│   ├── document.pdf
│   ├── notes.docx
│   ├── data.xlsx
│   ├── presentation.pptx
│   └── knowledge.txt
│
├── ingest.py
│
└── faiss_index/
    └── generated automatically
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

Install the required Python packages:

```bash
pip install langchain-community langchain-text-splitters langchain-ollama faiss-cpu
```

Depending on your document types and environment, additional dependencies required by the LangChain document loaders may also be needed.

## 🦙 Ollama Setup

This project uses the following local embedding model:

```text
nomic-embed-text
```

The source code initializes Ollama embeddings with this model.

Make sure Ollama is installed and the embedding model is available before running the script.

Example:

```bash
ollama pull nomic-embed-text
```

## 📥 Add Your Own Data

Create a folder named:

```text
data
```

Put your documents inside it.

Example:

```text
data/
├── AI.pdf
├── college.docx
├── dataset.xlsx
├── presentation.pptx
└── information.txt
```

You don't need to manually specify every file. The script automatically searches inside the `data` folder.

## ▶️ Run

Run:

```bash
python ingest.py
```

The program will:

1. Find documents inside `data/`
2. Load the supported files
3. Extract their content
4. Split the content into chunks
5. Generate embeddings
6. Create a FAISS vector database
7. Save the database locally

The current chunk configuration is:

```python
chunk_size=600
chunk_overlap=80
```

This is defined in the source code using `RecursiveCharacterTextSplitter`.

## 🗃️ FAISS Database

After successful execution, the vector database is saved in:

```text
faiss_index/
```

The source code creates the database with:

```python
FAISS.from_documents(
    chunks,
    embeddings
)
```

and saves it locally using:

```python
db.save_local(FAISS_DIR)
```

The script reports the number of loaded documents and generated chunks, and finally prints the location of the FAISS index.

## 🔐 Offline / Local Processing

The embeddings are generated using a local Ollama model rather than requiring a cloud embedding API. This makes the project suitable for experimenting with **local RAG systems and private document knowledge bases**.

## 🤖 Use Cases

This indexing pipeline can be used as the data-processing component for:

* Custom AI assistants
* RAG chatbots
* Personal knowledge bases
* College project assistants
* Document question-answering systems
* Local/private AI applications
* JARVIS-style assistants

## ⚠️ Important

This repository provides the **data ingestion and indexing source code**.

It does **not** provide a complete chatbot or question-answering system by itself.

After generating the FAISS database, you need to connect it to a retrieval and LLM layer to ask questions about your documents.

## 🛠️ Technologies

* Python
* LangChain
* Ollama
* FAISS
* PyPDF
* DOCX
* Excel
* PowerPoint
* RAG
* Vector Embeddings

## 📌 Customization

You can change the data directory in `ingest.py`:

```python
DATA_DIR = Path("data")
```

You can also change the output FAISS directory:

```python
FAISS_DIR = "faiss_index"
```

These paths are defined near the beginning of the source code.

## 🔮 Future Improvements

* [ ] Add Markdown support
* [ ] Add CSV support
* [ ] Add HTML/web-page ingestion
* [ ] Add automatic document metadata
* [ ] Add incremental indexing
* [ ] Add duplicate-document detection
* [ ] Add RAG chat interface
* [ ] Connect with a local LLM
* [ ] Add FastAPI API
* [ ] Add web-based UI
* [ ] Add automatic FAISS index updating

## 👨‍💻 Author

**Rupesh Tandan**

Part of the **SANIMA AI project**.

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ star and using it in your own AI/RAG experiments.
