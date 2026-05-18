"""AI Documentation Writer CLI"""
import click
from .generator import generate_docs, generate_readme, add_comments

@click.group()
def main():
    """AI-powered documentation generator"""
    pass

@main.command()
@click.argument('path')
@click.option('--output', '-o', default='./docs', help='Output directory')
@click.option('--format', '-f', default='markdown', help='Output format')
def generate(path, output, format):
    """Generate documentation for code"""
    click.echo(f"Generating docs for {path}...")
    generate_docs(path, output, format)
    click.echo(f"✓ Documentation generated in {output}")

@main.command()
@click.option('--output', '-o', default='README.md', help='Output file')
@click.option('--badges/--no-badges', default=True)
def readme(output, badges):
    """Generate README from code"""
    click.echo("Generating README...")
    generate_readme(output, badges)
    click.echo(f"✓ README generated: {output}")

@main.command()
@click.argument('path')
@click.option('--in-place', is_flag=True, help='Modify files in place')
@click.option('--dry-run', is_flag=True, help='Preview without modifying')
def comments(path, in_place, dry_run):
    """Add inline comments to code"""
    click.echo(f"Adding comments to {path}...")
    add_comments(path, in_place, dry_run)
    click.echo("✓ Comments added")

if __name__ == '__main__':
    main()
