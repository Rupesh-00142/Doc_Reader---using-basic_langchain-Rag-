from fastapi import FastAPI
from pydantic import BaseModel
from langchain_community.vectorstores import FAISS
from langchain.embeddings import OllamaEmbeddings
from langchain.llms import Ollama
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate

app = FastAPI()

vectorstore = FAISS.load_local(
    "faiss_index",
    OllamaEmbeddings(model="llama3")
)

memory = ConversationBufferMemory(return_messages=True)

SYSTEM_PROMPT = """
You understand questions in Hindi and English.
You MUST always answer in English.
Use only the provided documents.
If the answer is not found, say:
"This information is not available in the documents."
"""

prompt = PromptTemplate(
    template=SYSTEM_PROMPT + "\n\nContext:\n{context}\n\nQuestion:\n{question}",
    input_variables=["context", "question"],
)

class Query(BaseModel):
    question: str

@app.post("/ask")
def ask(q: Query):
    llm = Ollama(model="llama3")

    chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(),
        memory=memory,
        combine_docs_chain_kwargs={"prompt": prompt},
    )

    result = chain({"question": q.question})
    return {"answer": result["answer"]}