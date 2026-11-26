import os

TITLE = "Notary Public for Pinky Promises"

# Mirror the sealed gate: UTF-8 text of 1 to 60 characters, not only white space.
assert 1 <= len(TITLE) <= 60 and TITLE.strip(), "title fails the gate"
assert "\n" not in TITLE and "\r" not in TITLE, "title must be one line"
data = TITLE.encode("utf-8")
assert data.decode("utf-8") == TITLE

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "wb") as f:
    f.write(data)
