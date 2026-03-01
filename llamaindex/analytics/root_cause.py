import sqlite3
import json
from collections import Counter


DB_PATH = "analytics.db"


def connect():
    return sqlite3.connect(DB_PATH)


def load_clusters():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            cluster_id,
            product,
            issue_type,
            issue_count,
            severity,
            batch,
            region,
            start_date,
            end_date,
            examples
        FROM issue_clusters
    """)

    rows = cur.fetchall()
    conn.close()
    return rows


def infer_root_cause(cluster):
    (
        cluster_id,
        product,
        issue_type,
        count,
        severity,
        batch,
        region,
        start,
        end,
        examples
    ) = cluster

    reasons = []
    confidence = 0

    # -------------------------------
    # Batch-related defects
    # -------------------------------
    if batch and "," not in batch and count >= 2:
        reasons.append(
            f"Repeated issues reported for same batch ({batch})."
        )
        confidence += 40

    # -------------------------------
    # Regional clustering
    # -------------------------------
    if region and "," not in region and count >= 2:
        reasons.append(
            f"Issues concentrated in region: {region}."
        )
        confidence += 20

    # -------------------------------
    # Quality / Safety issues
    # -------------------------------
    if issue_type.lower() in ["quality", "safety"]:
        reasons.append(
            "Failure mode indicates possible manufacturing or packaging defect."
        )
        confidence += 20

    # -------------------------------
    # Competition-related
    # -------------------------------
    if issue_type.lower() == "competition":
        reasons.append(
            "Likely competitor-driven pressure or misinformation."
        )
        confidence += 25

    # -------------------------------
    # Pricing pressure
    # -------------------------------
    if issue_type.lower() == "pricing":
        reasons.append(
            "Price sensitivity in market leading to brand substitution."
        )
        confidence += 20

    # -------------------------------
    # Final inference
    # -------------------------------
    if confidence >= 70:
        level = "High"
    elif confidence >= 40:
        level = "Medium"
    else:
        level = "Low"

    root_cause = " ".join(reasons)

    return {
        "cluster_id": cluster_id,
        "product": product,
        "issue_type": issue_type,
        "confidence": level,
        "root_cause": root_cause,
        "supporting_factors": reasons
    }


def store_root_causes(results):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS root_causes (
        cluster_id INTEGER,
        product TEXT,
        issue_type TEXT,
        confidence TEXT,
        root_cause TEXT,
        factors TEXT
    )
    """)

    cur.execute("DELETE FROM root_causes")

    for r in results:
        cur.execute("""
            INSERT INTO root_causes
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            r["cluster_id"],
            r["product"],
            r["issue_type"],
            r["confidence"],
            r["root_cause"],
            json.dumps(r["supporting_factors"])
        ))

    conn.commit()
    conn.close()


def run():
    clusters = load_clusters()

    results = []
    for c in clusters:
        results.append(infer_root_cause(c))

    store_root_causes(results)

    print("✅ Root cause analysis completed")


if __name__ == "__main__":
    run()
