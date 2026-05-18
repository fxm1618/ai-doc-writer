
def generate_docs(path, output, format):
    """Generate documentation for code files"""
    path_obj = Path(path)
    output_obj = Path(output)
    output_obj.mkdir(parents=True, exist_ok=True)
    
    if path_obj.is_file():
        code = path_obj.read_text()
        docs = analyze_code(code, "generate comprehensive API documentation")
        (output_obj / f"{path_obj.stem}.md").write_text(docs)
    else:
        for file in path_obj.rglob("*.py"):
            code = file.read_text()
            docs = analyze_code(code, "generate API documentation")
            (output_obj / f"{file.stem}.md").write_text(docs)

def generate_readme(output, badges):
    """Generate README from project structure"""
    code = Path('.').read_text() if Path('main.py').exists() else ""
    task = "generate a comprehensive README with installation, usage, and examples"
    if badges:
        task += " including badges"
    readme = analyze_code(code, task)
    Path(output).write_text(readme)

def add_comments(path, in_place, dry_run):
    """Add inline comments to code"""
    path_obj = Path(path)
    code = path_obj.read_text()
    commented = analyze_code(code, "add clear docstrings and inline comments")
    
    if dry_run:
        print(commented)
    elif in_place:
        path_obj.write_text(commented)
