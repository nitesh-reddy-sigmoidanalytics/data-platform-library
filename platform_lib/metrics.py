def emit_metric(name: str, value: int, tags: dict | None = None):
    print(f"[METRIC] {name}={value.upper()} tags={tags}")
