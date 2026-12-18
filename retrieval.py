from langchain_openai import ChatOpenAI, OpenAIEmbeddings  
from pymongo import MongoClient
from langchain_mongodb import MongoDBAtlasVectorSearch

client = MongoClient("", tlsAllowInvalidCertificates =True)

api_key = ""

db = client["smmpisr"]
collection = db["pdfDoc"]
embedding = OpenAIEmbeddings(api_key=api_key)
vector_store = MongoDBAtlasVectorSearch(
    collection=collection,
    embedding=embedding,
    index_name="smmpisr_index"
)
query = "mehsana tour location?"

ans = vector_store.similarity_search(query=query, k=3)
print(ans)
context = "".join([doc.page_content for doc in ans])

print("Context:", context)

prompt = f"""answer based on following context only.
if answer is not found in context, say "I don't know".
Context: {context}
Question: {query}
"""

llm = ChatOpenAI(model="gpt-4.1-mini",api_key=api_key)
response = llm.invoke(prompt)
print("Answer:", response.content)
