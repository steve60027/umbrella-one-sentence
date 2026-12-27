import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("My umbrella didn't break, it heroically sacrificed itself so the rain could finally get my autograph.")
