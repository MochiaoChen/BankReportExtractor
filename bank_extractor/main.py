import os
import argparse
import sys

# Ensure the current directory is in path to import modules if running as script
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from bank_extractor.pdf_loader import load_pdf_content
from bank_extractor.extractor import extract_info_from_text
from bank_extractor.exporter import export_to_excel

def main():
    parser = argparse.ArgumentParser(description="Extract bank report data to Excel.")
    parser.add_argument("folder", help="Path to the folder containing PDF reports")
    parser.add_argument("--output", default="bank_reports_summary.xlsx", help="Output Excel filename")
    
    args = parser.parse_args()
    
    folder_path = args.folder
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' does not exist.")
        return

    pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith(".pdf")]
    
    if not pdf_files:
        print(f"No PDF files found in {folder_path}.")
        return

    print(f"Found {len(pdf_files)} PDF files. Starting processing...")
    
    all_reports_data = []

    for filename in pdf_files:
        filepath = os.path.join(folder_path, filename)
        print(f"\nProcessing {filename}...")
        
        # 1. Load Text
        text = load_pdf_content(filepath)
        if not text:
            print(f"Skipping {filename} due to empty text extraction.")
            continue
            
        print(f"  Extracted {len(text)} chars.")
            
        # 2. Extract Info (LLM)
        report_data = extract_info_from_text(text)
        
        # 3. Collect
        all_reports_data.append(report_data)
        print("  Extraction complete.")

    # 4. Export
    if all_reports_data:
        export_to_excel(all_reports_data, args.output)

if __name__ == "__main__":
    main()
