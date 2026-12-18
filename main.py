import os

ENTRY = "Priya, 1,847 abandoned carts cost checkout $18,400/week - reply 'carts' / Your 3am deploy failed twice - reply 'logs' / Still hiring 2 reps? Reply 'close' and I vanish / Wrong Priya? Reply 'no'"
CAP = 280

assert ENTRY.isascii() and 1 <= len(ENTRY.encode()) <= CAP and len(ENTRY.split()) < 40
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii") as f:
    f.write(ENTRY)
print(len(ENTRY.encode()), len(ENTRY.split()))
