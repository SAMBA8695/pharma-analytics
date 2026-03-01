from llama_index.core import VectorStoreIndex
from llama_index.core import StorageContext
from vector_store import vector_store
from llama_index.core.response_synthesizers import ResponseMode
import settings  # noqa

def query_loop():
    storage_context = StorageContext.from_defaults(
        vector_store=vector_store
    )

    index = VectorStoreIndex.from_vector_store(
        vector_store,
        storage_context=storage_context
    )

    engine = index.as_query_engine(
        #FOR QWEN
        # similarity_top_k=6,
        # response_mode=ResponseMode.TREE_SUMMARIZE

        #FOR LLAMA
        similarity_top_k=4,
        response_mode=ResponseMode.REFINE
    )

    while True:
        q = input("\nAsk → ")
        if q.lower() == "exit":
            break

        response = engine.query(q)
        print("\n", response)

if __name__ == "__main__":
    query_loop()
