
def validate_chain(chain, difficulty):
    errors = []
    invalid_blocks = []

    target = "0" * difficulty

    for i, block in enumerate(chain):
        block_errors = []

        # 1. Memeriksa hash blok
        calculated_hash = block.calculate_hash()

        if block.hash != calculated_hash:
            block_errors.append("Hash mismatch")

        # 2. Memeriksa Proof of Work
        if not block.hash.startswith(target):
            block_errors.append("Invalid Proof of Work")

        # 3. Memeriksa urutan indeks
        if block.index != i:
            block_errors.append("Invalid block index")

        # 4. Memeriksa previous_hash
        if i == 0:
            if block.previous_hash != "0":
                block_errors.append("Invalid genesis reference")
        else:
            expected_previous_hash = chain[i - 1].hash

            if block.previous_hash != expected_previous_hash:
                block_errors.append("Previous hash mismatch")

        if block_errors:
            invalid_blocks.append({
                "index": block.index,
                "errors": block_errors
            })

            errors.extend([
                f"Block {block.index}: {error}"
                for error in block_errors
            ])

    return {
        "valid": len(errors) == 0,
        "total_blocks": len(chain),
        "invalid_blocks": invalid_blocks,
        "errors": errors
    }
