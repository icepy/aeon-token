p = "memory/MEMORY.md"
bad = []
for i, line in enumerate(open(p, encoding="utf-8"), 1):
    s = line.rstrip("\n")
    if len(s) > 300:
        bad.append((i, len(s)))
print("超 300 字符行:", bad if bad else "无")
print("总字节:", len(open(p, "rb").read()))
print("行数:", sum(1 for _ in open(p, encoding="utf-8")))
