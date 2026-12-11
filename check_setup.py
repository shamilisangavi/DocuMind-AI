import sys
import importlib.metadata as md

print("=" * 50)
print("DocuMind AI - Environment Check")
print("=" * 50)
print(f"Python version : {sys.version.split()[0]}")

packages = [
    "PyPDF2",
    "langchain",
    "langchain-community",
    "langchain-text-splitters",
    "sentence-transformers",
    "faiss-cpu",
    "ollama",
    "streamlit",
]

all_ok = True
for pkg in packages:
    try:
        print(f"[OK]      {pkg:28} {md.version(pkg)}")
    except md.PackageNotFoundError:
        print(f"[MISSING] {pkg}")
        all_ok = False

print("-" * 50)
if all_ok:
    print("All libraries installed. Day 1 setup complete!")
else:
    print("Some libraries are missing. Re-run the pip install command.")
