from langchain_openai import EmbeddingsOpenAI;
from dotenv import load_dotenv;
load_dotenv()
model=EmbeddingsOpenAI(model='text-embedding-3-large',dimension=32)
document=[
    "Delhi is Capital of India",
    "Kolkata is capitla of west bengal",
    "paris is capital of france"
]
result=model.embed_documents(document)
print(str(result))