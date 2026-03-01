from llama_index.core import Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama

Settings.embed_model = HuggingFaceEmbedding(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

Settings.chunk_size = 300
Settings.chunk_overlap = 60

Settings.llm = Ollama(
    model="qwen2.5:3b",
    temperature=0.2,
    num_predict=250,
    top_p=0.9,
    top_k=40,
    repeat_penalty=1.1,
    request_timeout=180
)

# Settings.llm = Ollama(
#     model="llama3.1:8b",
#     temperature=0.2,
#     num_predict=200,   
#     top_p=0.9,
#     top_k=40,
#     repeat_penalty=1.05,
#     request_timeout=240
# )
