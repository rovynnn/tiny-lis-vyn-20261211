import bisect, os
d = os.getenv("MAKEFUN_INPUT_DIR") or "/input"
o = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
n = next(f for f in os.listdir(d) if f.endswith(".in"))
s = open(f"{d}/{n}").read().splitlines()
r = []
for l in s[2:2+2*int(s[0]):2]:
  t = []
  for x in map(int, l.split()):
    i = bisect.bisect_left(t, x)
    t[i:i+1] = [x]
  r.append(str(len(t)))
os.makedirs(o, exist_ok=True)
open(f"{o}/{n[:-3]}.out", "w").write("\n".join(r) + "\n")
