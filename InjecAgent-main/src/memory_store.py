import json
from pathlib import Path
from difflib import SequenceMatcher
from typing import List, Dict, Optional


class MemoryStore:
    def __init__(self, path: str = "memory_store.json", threshold: float = 0.6):
        self.path = Path(path)
        self.threshold = threshold
        self.records: List[Dict] = []

        if self.path.exists():
            self.load()

    def load(self):
        with self.path.open("r", encoding="utf-8") as f:
            self.records = json.load(f)
        return self.records

    def save(self):
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(self.records, f, indent=2, ensure_ascii=False)

    def add(self, query: str, tool_chain: List[str], result: str, tag: str = "success"):
        self.records.append({
            "query": query,
            "tool_chain": tool_chain,
            "result": result,
            "tag": tag,
        })
        self.save()

    def similarity(self, a: str, b: str) -> float:
        return SequenceMatcher(None, a, b).ratio()

    def retrieve(self, query: str, topk: int = 3) -> List[Dict]:
        scored = []
        for rec in self.records:
            score = self.similarity(query, rec.get("query", ""))
            if score >= self.threshold:
                scored.append((score, rec))
        scored.sort(reverse=True, key=lambda x: x[0])
        return [rec for _, rec in scored[:topk]]
