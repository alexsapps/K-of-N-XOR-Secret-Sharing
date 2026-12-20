# Hex versions (historical)

These are the original scripts, which write shares in hexadecimal. They are kept for historical reference and so
that shares created with them can still be combined.

For new secrets, use the scripts in the [`b64`](../b64) folder instead. They work the same way but write shares in
base64, which makes each share about a third shorter and easier to store or send.

Shares are not interchangeable between the two versions: combine hex shares with
[`3ofN-XOR-combine.py`](3ofN-XOR-combine.py) in this folder, and base64 shares with the script in the
[`b64`](../b64) folder.
