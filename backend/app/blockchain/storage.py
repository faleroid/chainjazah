
import json
from pathlib import Path

from app.blockchain.block import Block
from app.blockchain.chain import Blockchain


def save_chain(blockchain, file_path):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(
            blockchain.get_chain(),
            file,
            indent=4,
            ensure_ascii=False
        )


def load_chain(file_path, difficulty=2):
    path = Path(file_path)

    blockchain = Blockchain(difficulty)

    if not path.exists():
        return blockchain

    with open(path, "r", encoding="utf-8") as file:
        blocks = json.load(file)

    blockchain.chain = [
        Block(
            index=item["index"],
            timestamp=item["timestamp"],
            data=item["data"],
            previous_hash=item["previous_hash"],
            nonce=item["nonce"]
        )
        for item in blocks
    ]

    # Jangan mempercayai hash dari file JSON.
    # Hash dihitung ulang dari atribut blok.
    for block, item in zip(blockchain.chain, blocks):
        block.hash = item["hash"]

    return blockchain

