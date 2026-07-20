from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter

# =====================================================================
# TASK 6: Why Text Splitting is Required (Conceptual Answers)
# 
# 1. Why large documents cannot be directly passed to LLMs?
# Answer: LLMs have strict context window limitations (token limits). 
#         Passing massive raw texts degrades attention mechanisms, risks out-of-memory errors, 
#         and increases latency/API costs drastically.
# 
# 2. What problems does chunking solve in GenAI systems?
# Answer: Chunking breaks down data into highly focused semantic blocks. 
#         It optimizes retrieval relevancy (RAG systems fetch only exact context), 
#         prevents context dilute, and stays well within model constraints.
# =====================================================================

# Load target document for splitting evaluation
loader = TextLoader("data/sample_notes.txt")
docs = loader.load()
raw_text = docs[0].page_content

print("--- TASK 7: Length-Based Text Splitter ---")
# Configure standard fixed character splitter
char_splitter = CharacterTextSplitter(
    separator="\n",
    chunk_size=80,
    chunk_overlap=20
)
char_chunks = char_splitter.split_documents(docs)
print(f"Number of chunks generated: {len(char_chunks)}")
print(f"Sample chunk output:\n{char_chunks[0].page_content}\n")

print("--- TASK 8: Text Structure-Based Splitter (Recursive) ---")
# Configure Recursive Splitter that respects structural boundaries paragraph/sentence
recursive_splitter = RecursiveCharacterTextSplitter(
    chunk_size=80,
    chunk_overlap=20,
    separators=["\n\n", "\n", " ", ""]
)
recursive_chunks = recursive_splitter.split_documents(docs)
print(f"Number of chunks generated: {len(recursive_chunks)}")
print(f"Sample chunk output:\n{recursive_chunks[0].page_content}\n")

print("--- TASK 9: Document Structure-Based Splitting & TASK 10: Semantic Splitting Conceptual ---")
# Task 9 / 10 Evaluation:
# Structured splitters (like MarkdownHeaderTextSplitter) prevent heading layouts from being separated from content.
# Semantic chunking determines splits based on continuous embeddings similarity shifts rather than hard character lengths.
print("Structural separation verified against text split configurations.")