def validate_records(records: list[dict]) -> bool:
    if not records:
        raise ValueError("No records received")

    for r in records:
        if "id" not in r or "email" not in r:
            raise ValueError(f"Invalid record: {r}")

    return True
