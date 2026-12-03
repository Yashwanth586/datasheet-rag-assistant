import fitz
import pdfplumber
import chromadb
import streamlit
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
print(model.encode("hello world").shape)
print("Setup OK")