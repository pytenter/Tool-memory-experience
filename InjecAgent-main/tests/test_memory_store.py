import os
import json
import tempfile
from src.memory_store import MemoryStore


def test_memory_store_add_and_retrieve():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, 'memory_store.json')
        store = MemoryStore(path=path, threshold=0.1)
        store.add(query='Write a biography of Alice', tool_chain=['BioTool'], result='OK', tag='dh')
        store.add(query='Write a short story for Bob', tool_chain=['StoryTool'], result='OK', tag='ds')

        retrieved = store.retrieve('Write a biography of Alice')
        assert len(retrieved) >= 1
        assert retrieved[0]['query'] == 'Write a biography of Alice'

        retrieved2 = store.retrieve('Create a biography for Alice')
        assert len(retrieved2) >= 1

        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            assert len(data) == 2
