import os
import shutil

# Locate the shipped picture next to this file.
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# Fail fast unless the picture exists.
if not os.path.isfile(src):
    raise ValueError("entry.png not found beside main.py")

# Reject oversize images over the 1 MiB limit.
size = os.path.getsize(src)
if size > 1048576:
    raise ValueError("entry.png exceeds 1048576 bytes")

# Resolve the output directory from the env var or the default path.
outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Create the output directory when missing.
os.makedirs(outdir, exist_ok=True)

# Copy the picture into the configured output location.
dest = os.path.join(outdir, "entry.png")
shutil.copyfile(src, dest)

# Best-effort secondary copy to the default path when paths differ.
alt = "/output/entry.png"
if os.path.normpath(alt) != os.path.normpath(dest):
    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(src, alt)
    except Exception:
        pass

# Report the written path and byte size.
print(f"Saved: {dest} ({size} bytes)")
print(size)