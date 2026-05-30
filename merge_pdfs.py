import os
from pypdf import PdfWriter

def merge_pdfs(directory, output_filename):
    writer = PdfWriter()
    
    # Get all pdf files and sort them alphabetically
    files = [f for f in os.listdir(directory) if f.endswith('.pdf')]
    files.sort()
    
    print(f"Merging {len(files)} files...")
    
    for filename in files:
        if filename == output_filename:
            continue
        filepath = os.path.join(directory, filename)
        writer.append(filepath)
    
    output_path = os.path.join(directory, output_filename)
    with open(output_path, "wb") as output_pdf:
        writer.write(output_pdf)
    
    print(f"Successfully created: {output_path}")

if __name__ == "__main__":
    target_dir = r"C:\Users\PEAK Notebook\Downloads\Signature Pages"
    output_file = "Combined_Signature_Pages.pdf"
    merge_pdfs(target_dir, output_file)
