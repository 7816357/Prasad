import os

def extract_all_code(root_dir, output_file):
    # Exclude these directories
    exclude_dirs = {'.venv', '__pycache__', '.github', 'uploads', '.git'}
    
    # Include these extensions
    include_exts = {'.py', '.html', '.css', '.js', '.txt', '.md', '.ps1'}
    
    with open(output_file, 'w', encoding='utf-8') as out_f:
        out_f.write("# Project Source Code\n\n")
        
        for root, dirs, files in os.walk(root_dir):
            # Remove excluded directories
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            
            for file in files:
                ext = os.path.splitext(file)[1].lower()
                if ext in include_exts:
                    file_path = os.path.join(root, file)
                    rel_path = os.path.relpath(file_path, root_dir)
                    
                    # Skip the output file itself or the conversion scripts
                    if file in ['extract_code.py', 'convert.py', 'all_project_code.md', 'project_report.md', 'comprehensive_final_report.md', 'academic_final_report.md', 'report_structured_v2.md']:
                        continue
                    
                    out_f.write(f"## File: {rel_path}\n")
                    
                    # Map extension to markdown language
                    lang = 'python' if ext == '.py' else \
                           'html' if ext == '.html' else \
                           'css' if ext == '.css' else \
                           'javascript' if ext == '.js' else \
                           'powershell' if ext == '.ps1' else 'text'
                           
                    out_f.write(f"```{lang}\n")
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                            out_f.write(content)
                            if not content.endswith('\n'):
                                out_f.write('\n')
                    except Exception as e:
                        out_f.write(f"# Could not read file: {e}\n")
                    out_f.write("```\n\n")

if __name__ == "__main__":
    extract_all_code(r"c:\Users\ADMIN\Desktop\hariPrasad.n", r"c:\Users\ADMIN\Desktop\hariPrasad.n\all_project_code.md")
