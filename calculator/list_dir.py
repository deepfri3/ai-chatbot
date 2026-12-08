import os, sys
path = sys.argv[1] if len(sys.argv) > 1 else '.'
for entry in os.listdir(path):
    full = os.path.join(path, entry)
    if os.path.isdir(full):
        print(f"[DIR]  {entry}")
    else:
        print(f"[FILE] {entry}")