def greeting(name):
    """Return the greeting for the sandbox demonstration."""
    if not name.strip():
        name = "developer"
    return f"Hello, {name}!"
