import os
from langchain_community.document_loaders import DirectoryLoader, WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Task 11: Unified Preprocessing Pipeline Function
def load_and_split_documents(path_or_url: str):
    """
    Identifies if input string points to a remote Web URL or local system path,
    executes target ingestion pipelines, and returns clean split chunks.
    """
    # 1. Document Loading Strategy Selection
    if path_or_url.startswith("http://") or path_or_url.startswith("https://"):
        loader = WebBaseLoader(path_or_url)
    else:
        # Assumes directory check
        if os.path.isdir(path_or_url):
            loader = DirectoryLoader(path_or_url, glob="*.txt")
        else:
            raise ValueError("Provided path is not a valid directory or accessible URL string.")
    
    documents = loader.load()
    
    # 2. Structured Splitting Configuration
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=150,
        chunk_overlap=30,
        separators=["\n\n", "\n", " ", ""]
    )
    
    chunks = splitter.split_documents(documents)
    return chunks

# Execute pipeline on local directory
print("--- Running Ingestion Pipeline on Local Directory ---")
try:
    local_chunks = load_and_split_documents("data")
    print(f"Total processed chunks returned: {len(local_chunks)}")
    if local_chunks:
        print(f"Sample pipeline chunk: {local_chunks[0].page_content}\n")
except Exception as e:
    print(f"Local Pipeline execution aborted: {e}\n")

# =====================================================================
# TASK 12: Observations & Insights
# 
# 1. Which loader is used for which data type?
#    - TextLoader -> Plaintext (.txt notes)
#    - CSVLoader -> Tabular datasets (.csv files)
#    - PyPDFLoader -> Multi-page formatted files (.pdf documents)
#    - DirectoryLoader -> Bulk structural ingestion across mixed local types
#    - WebBaseLoader -> Unstructured HTML scraping from remote links
# 
# 2. Best splitter for:
#    - Small text: CharacterTextSplitter (simple exact limits are enough)
#    - Large PDFs: RecursiveCharacterTextSplitter (preserves sentence contexts)
#    - Web data: HTMLHeaderTextSplitter or Recursive (preserves contextual tags)
# 
# 3. Why chunk overlap is important?
#    - Chunk overlap prevents information loss or "context cutting" at split boundaries. 
#      It ensures semantic continuity across adjacent vectors so conversational models 
#      don't miss critical insights split right in half.
# =====================================================================
print("Pipeline telemetry execution finished successfully.")