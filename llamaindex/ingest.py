# from llama_index.core import (
#     SimpleDirectoryReader,
#     VectorStoreIndex,
#     StorageContext
# )

# from vector_store import vector_store
# import settings  # noqa

# def ingest():
#     documents = SimpleDirectoryReader(
#         input_dir="../data",
#         recursive=True
#     ).load_data()

#     storage_context = StorageContext.from_defaults(
#         vector_store=vector_store
#     )

#     VectorStoreIndex.from_documents(
#         documents,
#         storage_context=storage_context,
#         show_progress=True
#     )

#     print("✅ Data ingested into vector DB")

# if __name__ == "__main__":
#     ingest()

import hashlib
from pathlib import Path
from typing import List

from llama_index.core import (
    SimpleDirectoryReader,
    VectorStoreIndex,
    StorageContext,
    Document,
)

from qdrant_client.models import Filter, FieldCondition, MatchValue
from qdrant_client.http.exceptions import UnexpectedResponse

from vector_store import vector_store, client
import settings  # noqa


DATA_DIR = "../data"
COLLECTION = "pharma_data"


# --------------------------------------------------
# Utility: calculate file hash
# --------------------------------------------------

def compute_file_hash(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


# --------------------------------------------------
# Check if file already ingested
# --------------------------------------------------




def is_file_already_ingested(file_hash: str) -> bool:
    try:
        records, _ = client.scroll(
            collection_name=COLLECTION,
            scroll_filter=Filter(
                must=[
                    FieldCondition(
                        key="file_hash",
                        match=MatchValue(value=file_hash)
                    )
                ]
            ),
            limit=1
        )
        return len(records) > 0

    except UnexpectedResponse:
        # collection does not exist yet
        return False



# --------------------------------------------------
# Load documents safely
# --------------------------------------------------

def load_new_documents() -> List[Document]:
    reader = SimpleDirectoryReader(
        input_dir=DATA_DIR,
        recursive=True
    )

    documents = reader.load_data()
    new_documents = []

    for doc in documents:
        file_path = doc.metadata.get("file_path")

        if not file_path:
            continue

        file_hash = compute_file_hash(file_path)

        if is_file_already_ingested(file_hash):
            print(f"⏭️  Skipping already ingested file: {Path(file_path).name}")
            continue

        # attach metadata
        doc.metadata["file_hash"] = file_hash
        doc.metadata["source_file"] = Path(file_path).name

        new_documents.append(doc)

    return new_documents


# --------------------------------------------------
# Main ingestion
# --------------------------------------------------

def ingest():
    docs = load_new_documents()

    if not docs:
        print("✅ No new files found. Vector DB already up to date.")
        return

    storage_context = StorageContext.from_defaults(
        vector_store=vector_store
    )

    VectorStoreIndex.from_documents(
        docs,
        storage_context=storage_context,
        show_progress=True
    )

    print(f"✅ Ingested {len(docs)} new document(s)")


if __name__ == "__main__":
    ingest()

