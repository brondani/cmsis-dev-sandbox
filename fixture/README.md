# Sandbox support export

Run python bundle.py captures support.zip from this directory. Open support.zip or run python -m zipfile -l support.zip.

The two captured devices both produce boot.log. board-a timed out during sensor initialization and board-b is healthy. The capture files are synthetic and the fixture requires only Python's standard library.

Run python -m unittest -v test_bundle to check the member paths and contents.
