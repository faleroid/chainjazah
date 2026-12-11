from app.blockchain.chain import Blockchain

def test_genesis_block():
    blockchain = Blockchain(difficulty=2)

    assert len(blockchain.chain) == 1
    assert blockchain.chain[0].index == 0
    assert blockchain.chain[0].previous_hash == "0"


def test_add_block():
    blockchain = Blockchain(difficulty=2)

    blockchain.add_block({
        "nomor_ijazah": "IJZ/2026/0001",
        "nama": "Andi"
    })

    assert len(blockchain.chain) == 2
    assert blockchain.chain[1].index == 1
    assert blockchain.is_chain_valid()


def test_multiple_blocks():
    blockchain = Blockchain(difficulty=2)

    for i in range(3):
        blockchain.add_block({
            "nomor_ijazah": f"IJZ/2026/{i + 1:04d}"
        })

    assert len(blockchain.chain) == 4
    assert blockchain.is_chain_valid()


def test_detect_data_tampering():
    blockchain = Blockchain(difficulty=2)

    blockchain.add_block({
        "nomor_ijazah": "IJZ/2026/0001",
        "nama": "Andi"
    })

    blockchain.chain[1].data["nama"] = "Budi"

    assert not blockchain.is_chain_valid()


def test_detect_hash_tampering():
    blockchain = Blockchain(difficulty=2)

    blockchain.add_block({
        "nomor_ijazah": "IJZ/2026/0001"
    })

    blockchain.chain[1].hash = "0000fakehash"

    assert not blockchain.is_chain_valid()

