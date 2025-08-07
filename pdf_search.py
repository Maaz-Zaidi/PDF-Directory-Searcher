#!/usr/bin/env python3
import os
import sys

try:
    from PyPDF2 import PdfReader
except ImportError:
    print("you don't have PyPDF2. Install it with:\n    pip install PyPDF2")
    sys.exit(1)

def search_pdfs(root_dir: str, search_text: str):
    matches = []
    for dirpath, _, filenames in os.walk(root_dir):
        for fname in filenames:
            if not fname.lower().endswith('.pdf'):
                continue
            full_path = os.path.join(dirpath, fname)
            try:
                reader = PdfReader(full_path)
            except Exception as e:
                print(f"[!!!] Could not open {full_path!r}: {e}  :(")
                continue

            for i, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                if search_text.lower() in text.lower():
                    matches.append((fname, full_path, i))
    return matches

def main():
    root = input("Enter root folder path (Enter for current directory): ").strip()
    if not root:
        root = os.getcwd()
    if not os.path.isdir(root):
        print(f"[!!!] {root!r} is not a directory!!")
        return

    query = input("Search: ").strip()
    if not query:
        print("[!!!] No search text provided. Exiting...")
        return

    results = search_pdfs(root, query)

    if results:
        print(f"\nFound {len(results)} match(es) for {query!r}:")
        for fname, path, page in results:
            print(f" • {fname} (page {page}): {path}")
    else:
        print(f"\nNo matches found for {query!r} under {root!r}.")

if __name__ == "__main__":
    main()
