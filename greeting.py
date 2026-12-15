def greet(name: str) -> str:
    """Return a greeting, defaulting to world for an empty name."""
    return f"Hello, {name or 'world'}!"
