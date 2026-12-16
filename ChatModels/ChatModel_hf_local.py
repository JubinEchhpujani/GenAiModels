from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
from dotenv import load_dotenv
load_dotenv();
llm=HuggingFaceEndpoint(
    model-id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text",
    pipeline_kwargs=dict(
        temperature=1.5,
        max_new_tokens=100
    )
)
model=HuggingFaceEndpoint(llm)
result=model.invoke("What is capitla of India")
print(result.content);