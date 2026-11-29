total = 0
with open("world_writable.txt", "r") as txts:
    for txt in txts:
        txt = txt.strip()
        print(f"WARNING: World-writable file found: {txt}")
        total += 1
    print(f"Audit complete. Found {total} vulnerable files")