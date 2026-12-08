import os

ENTRY = (
    "Toast the dry noodle brick in its oil until the edges crackle amber, "
    "then add water: each springy strand tastes roasted and nutty, "
    "the broth suddenly deep as a long simmer."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
