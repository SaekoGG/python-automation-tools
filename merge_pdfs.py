from pathlib import Path
from pypdf import PdfWriter

def merge_pdfs(input_dir: str, output_file: str = "merged_output.pdf") -> None:
    folder = Path(input_dir)
    pdf_files = sorted(folder.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDF files found in '{input_dir}'.")
        return

    writer = PdfWriter()
    for pdf in pdf_files:
        print(f"Adding: {pdf.name}")
        writer.append(str(pdf))

    output_path = folder / output_file
    with open(output_path, "wb") as f:
        writer.write(f)
    print(f"Successfully merged {len(pdf_files)} PDFs into '{output_path}'.")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python merge_pdfs.py <directory_path> [output_filename]")
    else:
        out = sys.argv[2] if len(sys.argv) >= 3 else "merged_output.pdf"
        merge_pdfs(sys.argv[1], out)
