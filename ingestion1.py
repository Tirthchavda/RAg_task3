from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from pymongo import MongoClient

api_key = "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"


loader = PyPDFLoader("mehsana_itinerary.pdf") 
document = loader.load()

text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
docs = text_splitter.split_documents(document)
print(docs)

embeddings = OpenAIEmbeddings(api_key=api_key)

client = MongoClient("mongodb+srv://tcpro728_db_user:tirthchavda@cluster0.c6lotzb.mongodb.net/?appName=Cluster0", tlsAllowInvalidCertificates =True)

db = client["smmpisr"]
collection = db["pdfDoc"]

for doc in docs:
  embedding = embeddings.embed_query(doc.page_content)
  document_data = {
      "text": doc.page_content,
      "embedding": embedding,
      "page": doc.metadata.get("page", 0),  
  }
  collection.insert_one(document_data)

print("PDF Documents ingested and stored in MongoDB.")