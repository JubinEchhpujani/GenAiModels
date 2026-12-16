from langchain_openai import EmbeddingsOpenAI;
from dotenv import load_dotenv;
load_dotenv()
model=EmbeddingsOpenAI(model='text-embedding-3-large',dimension=32)
result=model.embed_query("what is capital of india ")
print(str(result))