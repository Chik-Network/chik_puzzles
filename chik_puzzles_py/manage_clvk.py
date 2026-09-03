from clvk_rs import Program


def generate_hash_bytes(clvk_bytes: bytes) -> bytes:
    serialized_hash = Program.from_bytes(clvk_bytes).tree_hash()
    return serialized_hash
