import re
from markdown_pdf import MarkdownPdf, Section

def convert_md_to_pdf(input_md, output_pdf):
    with open(input_md, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Remove markdown anchor links e.g. [Introduction](#1-introduction) -> Introduction
    md_content = re.sub(r'\[([^\]]+)\]\(#[^\)]+\)', r'\1', md_content)
    
    pdf = MarkdownPdf(toc_level=2)
    pdf.add_section(Section(md_content))
    pdf.save(output_pdf)
    print(f"Successfully converted {input_md} to {output_pdf}")

if __name__ == "__main__":
    import sys
    convert_md_to_pdf(sys.argv[1], sys.argv[2])
