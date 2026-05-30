import pdfplumber
import os
import sys

# Change to target directory
os.chdir(r'C:\Users\PEAK Notebook\Desktop\New folder (2)')

pdf_files = ["กด.pdf", "ดกด.pdf", "ดเ.pdf", "ะะะ.pdf"]

for pdf_file in pdf_files:
    print(f"\n========== {pdf_file} ==========")
    try:
        with pdfplumber.open(pdf_file) as pdf:
            full_text = ""
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    full_text += text + "\n"
            
            print(full_text[:4000])
            
            # Look for merchant/provider names
            print("\n--- Potential merchant names ---")
            lines = full_text.split('\n')
            for i, line in enumerate(lines):
                line = line.strip()
                if line and len(line) > 3:
                    # Look for common patterns
                    if any(kw in line for kw in ['ผู้ประกอบการ', 'ผู้รับเงิน', 'Payee', 'บริษัท', 'จำกัด', 'มหาชน', 'คลินิก', 'โรงพยาบาล', 'รพ.', 'เภสัช', 'ร้าน']):
                        print(f"[{i}] {line}")
                    # Also look for lines with numbers that might be amounts
                    elif re.search(r'\d{1,3},\d{3}\.\d{2}', line):
                        if i > 0:
                            print(f"[{i}] AMOUNT: {line}")
                            
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "="*50)
