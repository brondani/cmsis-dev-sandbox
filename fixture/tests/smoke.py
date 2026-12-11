from src.greeting import greeting

assert greeting("CMSIS") == "Hello, CMSIS!"
assert greeting("") == "Hello, developer!"
assert greeting(" Ada ") == "Hello,  Ada !", "Nonblank names should retain their spacing"
assert greeting(" \t\n") == "Hello, developer!", "Whitespace-only names should use the default greeting"
print("Sandbox smoke check passed (named, empty, padded, and whitespace-only).")
