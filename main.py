import os
parts = []
parts.append("Christmas morning: ")
parts.append("star on my head, ")
parts.append("lights down my front, ")
parts.append("47 ornaments facing ")
parts.append("the room and ")
parts.append("my back completely bare, ")
parts.append("a mullet by committee.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
