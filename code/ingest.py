from pathlib import Path
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

DOCS_DIR = Path("policy_pdfs")
INDEX_DIR = Path("faiss_index")


def build_vector_index():
    documents = []
    for pdf_path in DOCS_DIR.glob("*.pdf"):
        loader = PyPDFLoader(str(pdf_path))
        pages = loader.load()
        for page in pages:
            page.metadata["document_name"] = pdf_path.stem
        documents.extend(pages)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=900,
        chunk_overlap=150, 
        separators=["\nSection ", "\nClause ", "\n\n", "\n", " "],
    )
    chunks = splitter.split_documents(documents)

    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(str(INDEX_DIR))
    print(f"Indexed {len(chunks)} chunks from {len(documents)} pages into {INDEX_DIR}/")


if __name__ == "__main__":
    build_vector_index()
