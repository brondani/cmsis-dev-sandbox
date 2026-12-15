def greet(name: str) -> str:
    """Use world for blank input and preserve nonblank names as entered."""
    return f"Hello, {name if name.strip() else 'world'}!"
