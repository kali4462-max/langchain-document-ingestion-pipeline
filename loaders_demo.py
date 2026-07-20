import os
from langchain_community.document_loaders import (
    TextLoader,
    CSVLoader,
    PyPDFLoader,
    DirectoryLoader,
    WebBaseLoader
)

def run_loaders_demo():
    print("==========================================")
    print("   LANGCHAIN DOCUMENT LOADERS DEMO        ")
    print("==========================================")

    # --- TASK 1: Text Loader ---
    try:
        print("\n--- TASK 1: Text Loader ---")
        text_loader = TextLoader("data/sample_notes.txt")
        text_docs = text_loader.load()
        print(f"Number of documents loaded: {len(text_docs)}")
        print(f"Page content preview: {text_docs[0].page_content[:100]}...")
        print(f"Metadata: {text_docs[0].metadata}")
    except Exception as e:
        print(f"TextLoader Error: {e}")

    # --- TASK 2: CSV Loader ---
    try:
        print("\n--- TASK 2: CSV Loader ---")
        csv_loader = CSVLoader("data/sample_data.csv")
        csv_docs = csv_loader.load()
        print(f"Number of rows converted into documents: {len(csv_docs)}")
        print("Print sample document content:")
        print(csv_docs[0].page_content)
    except Exception as e:
        print(f"CSVLoader Error: {e}")

    # --- TASK 3: PDF Loader ---
    try:
        print("\n--- TASK 3: PDF Loader ---")
        pdf_loader = PyPDFLoader("data/sample_doc.pdf")
        pdf_docs = pdf_loader.load()
        print(f"Total pages in PDF: {len(pdf_docs)}")
        print("Sample page content preview:")
        print(pdf_docs[0].page_content[:200] if pdf_docs else "No content found.")
    except Exception as e:
        print(f"PDFLoader Error: {e}")

    # --- TASK 4: Directory Loader ---
    try:
        print("\n--- TASK 4: Directory Loader ---")
        # TextLoader explicitly used to avoid unstructured DLL issues on Windows
        dir_loader = DirectoryLoader("data/", glob="*.txt", loader_cls=TextLoader)
        dir_docs = dir_loader.load()
        print(f"Successfully loaded {len(dir_docs)} file(s) from directory.")
        print(f"Loaded file path: {dir_docs[0].metadata['source']}")
    except Exception as e:
        print(f"DirectoryLoader Error: {e}")

    # --- TASK 5: WebBase Loader ---
    try:
        print("\n--- TASK 5: WebBase Loader ---")
        web_loader = WebBaseLoader("https://python.langchain.com/docs/introduction/")
        web_docs = web_loader.load()
        print("Extracted textual content from public webpage.")
        print("Print the first 300 characters:")
        print(web_docs[0].page_content[:300].strip())
    except Exception as e:
        print(f"WebBaseLoader Error: {e}")

    print("\n==========================================")
    print("   ALL LOADERS EXECUTED SUCCESSFULLY!     ")
    print("==========================================")

if __name__ == "__main__":
    run_loaders_demo()