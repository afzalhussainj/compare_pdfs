import os
from pathlib import Path
from PyPDF2 import PdfReader
import difflib

def extract_text_from_pdf(pdf_path):
    try:
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""  # Handle None returns
        return text.strip()
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
        return None

def compare_pdfs(folder1, folder2):
    folder1_files = {f.name: f for f in Path(folder1).glob("*.pdf")}
    folder2_files = {f.name: f for f in Path(folder2).glob("*.pdf")}

    common_files = set(folder1_files.keys()) & set(folder2_files.keys())

    print(f"Found {len(common_files)} common files to compare.\n")

    for filename in sorted(common_files):
        path1 = folder1_files[filename]
        path2 = folder2_files[filename]

        text1 = extract_text_from_pdf(path1)
        text2 = extract_text_from_pdf(path2)

        if text1 is None or text2 is None:
            print(f"Skipping {filename} due to read errors.\n")
            continue

        if text1 != text2:
            print(f"❌ Difference found in: {filename}")
            diff = difflib.unified_diff(
                text1.splitlines(), text2.splitlines(),
                fromfile=f"{folder1}/{filename}", tofile=f"{folder2}/{filename}",
                lineterm=""
            )
            print("\n".join(list(diff)[:10]))  # Show only first 10 lines of diff
            print("...\n")
        else:
            print(f"✅ {filename} is identical.\n")

# Example usage:
compare_pdfs("folder1_path_here", "folder2_path_here")
