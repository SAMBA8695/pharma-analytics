# analytics/extract_issues.py

import json
from llama_index.core import VectorStoreIndex, StorageContext
from llama_index.core.response_synthesizers import ResponseMode

from llamaindex.analytics.schema import ISSUE_SCHEMA
from llamaindex.analytics.db import init_db, insert_issue
from llamaindex.vector_store import vector_store
import llamaindex.settings  # noqa


def extract_issues():

    init_db()

    storage_context = StorageContext.from_defaults(
        vector_store=vector_store
    )

    index = VectorStoreIndex.from_vector_store(
        vector_store,
        storage_context=storage_context
    )

    engine = index.as_query_engine(
        similarity_top_k=12,
        response_mode=ResponseMode.TREE_SUMMARIZE
    )

    prompt = f"""
You are an enterprise pharma analytics system.

Analyze the provided documents and extract ALL operational, business,
quality, safety, pricing, competition, logistics, or execution issues.

{ISSUE_SCHEMA}
"""

    response = engine.query(prompt)

    text = str(response)

    try:
        issues = json.loads(text)
    except Exception:
        print("❌ Failed to parse JSON")
        print(text)
        return

    count = 0

    for issue in issues:
        insert_issue(issue)
        count += 1

    print(f"✅ Extracted and stored {count} issues")


if __name__ == "__main__":
    extract_issues()
