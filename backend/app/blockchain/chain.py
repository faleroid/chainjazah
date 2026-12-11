
from app.blockchain.block import Block
from app.blockchain.validator import validate_chain


class Blockchain:
    def __init__(self, difficulty=2):
        self.chain = []
        self.difficulty = difficulty

        self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = Block(
            index=0,
            data={"message": "Genesis Block ChainIjazah"},
            previous_hash="0"
        )

        genesis_block.mine(self.difficulty)
        self.chain.append(genesis_block)

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        previous_block = self.get_latest_block()

        new_block = Block(
            index=len(self.chain),
            data=data,
            previous_hash=previous_block.hash
        )

        new_block.mine(self.difficulty)
        self.chain.append(new_block)

        return new_block

    def is_chain_valid(self):
        result = validate_chain(
            self.chain,
            self.difficulty
        )

        return result["valid"]

    def get_chain(self):
        return [
            block.to_dict()
            for block in self.chain
        ]

