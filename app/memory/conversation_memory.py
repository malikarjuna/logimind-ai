"""
Simple in-memory conversation store.

Later we will replace this with Redis,
MongoDB, PostgreSQL or another persistent
memory backend.
"""

MEMORY = {
    "last_awb": None,
    "history": [],
}