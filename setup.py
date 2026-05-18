from setuptools import setup, find_packages

setup(
    name="ai-doc-writer",
    version="1.0.0",
    description="Automatically generate documentation from code using AI",
    author="",
    license="MIT",
    packages=find_packages(),
    install_requires=[
        "anthropic>=0.20.0",
        "openai>=1.0.0",
        "click>=8.0.0",
        "rich>=13.0.0",
        "tree-sitter>=0.20.0",
    ],
    entry_points={
        "console_scripts": [
            "ai-doc=aidoc.cli:main",
        ],
    },
    python_requires=">=3.8",
)
