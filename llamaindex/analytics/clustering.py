import sqlite3
import json
from collections import defaultdict
from sentence_transformers import SentenceTransformer
from sklearn.cluster import DBSCAN


DB_PATH = "analytics.db"

EPS = 0.35
MIN_SAMPLES = 1


def connect():
    return sqlite3.connect(DB_PATH)


# --------------------------------------------------
# Tables
# --------------------------------------------------

def init_cluster_tables():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS issue_clusters (
        cluster_id INTEGER,
        product TEXT,
        issue_type TEXT,
        issue_count INTEGER,
        severity TEXT,
        batch TEXT,
        region TEXT,
        start_date TEXT,
        end_date TEXT,
        examples TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS cluster_members (
        cluster_id INTEGER,
        issue_id INTEGER
    )
    """)

    conn.commit()
    conn.close()


# --------------------------------------------------
# Load issues
# --------------------------------------------------

def load_issues():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            id,
            product,
            issue_type,
            description,
            severity,
            source,
            batch,
            region,
            date
        FROM issues
    """)

    rows = cur.fetchall()
    conn.close()
    return rows


# --------------------------------------------------
# Helpers
# --------------------------------------------------

def severity_rank(sev):
    return {"Low": 1, "Medium": 2, "High": 3}.get(sev, 1)


# --------------------------------------------------
# Clustering
# --------------------------------------------------

def cluster_issues(issues):
    texts = [i[3] for i in issues]

    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(texts)

    labels = DBSCAN(
        eps=EPS,
        min_samples=MIN_SAMPLES,
        metric="cosine"
    ).fit_predict(embeddings)

    clusters = defaultdict(list)

    for idx, label in enumerate(labels):
        clusters[label].append(issues[idx])

    return clusters


# --------------------------------------------------
# Store clusters
# --------------------------------------------------

def store_clusters(clusters):
    conn = connect()
    cur = conn.cursor()

    cur.execute("DELETE FROM issue_clusters")
    cur.execute("DELETE FROM cluster_members")

    for cluster_id, items in clusters.items():

        product = items[0][1]
        issue_type = items[0][2]

        max_sev = max(items, key=lambda x: severity_rank(x[4]))[4]

        batches = list(set(i[6] for i in items if i[6]))
        regions = list(set(i[7] for i in items if i[7]))
        dates = [i[8] for i in items if i[8]]

        examples = json.dumps([i[3] for i in items[:3]])

        cur.execute("""
            INSERT INTO issue_clusters
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            cluster_id,
            product,
            issue_type,
            len(items),
            max_sev,
            ",".join(batches) if batches else None,
            ",".join(regions) if regions else None,
            min(dates) if dates else None,
            max(dates) if dates else None,
            examples
        ))

        for issue in items:
            cur.execute("""
                INSERT INTO cluster_members
                VALUES (?, ?)
            """, (cluster_id, issue[0]))

    conn.commit()
    conn.close()


# --------------------------------------------------
# Main
# --------------------------------------------------

def run():
    init_cluster_tables()
    issues = load_issues()
    clusters = cluster_issues(issues)
    store_clusters(clusters)

    print("✅ Issue clusters created and stored")


if __name__ == "__main__":
    run()
