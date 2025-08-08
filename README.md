# PDF Comparison Tool

This Python script compares PDF files with the **same filenames** in two folders. It checks if the contents are different and shows a snippet of the differences using a text-based comparison.

---

## 📂 Features

- Compares all `.pdf` files with the same name in two folders.
- Detects content differences by extracting and comparing text.
- Shows a snippet of where files differ (up to 10 lines).
- Skips unreadable or corrupted PDFs.
- Works with both **relative** and **absolute paths**.

---

## 🛠 Requirements

- Python 3.6+
- [`PyPDF2`](https://pypi.org/project/PyPDF2/)

Install the required package with:

```bash
pip install PyPDF2
