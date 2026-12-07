from src.greeting import greeting

assert greeting("CMSIS") == "Hello, CMSIS!"
assert greeting("") == "Hello, developer!"
print("Sandbox smoke check passed.")
