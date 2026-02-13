def emit_metric(name: str, value: int, tags: dict | None = None):
    print(f"[METRIC] {name}={str(value).upper()} tags={tags}")