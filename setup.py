from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="dict-help",
    version="0.1.0",
    author="Tell Hensel",
    author_email="git@t3l.ls",
    description="A utility module for converting between flat and nested dictionaries",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/t3llscode/dict-help",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Utilities",
    ],
    python_requires=">=3.7",
    install_requires=[],
    keywords="dictionary, nested, flatten, utility, data-structure",
    project_urls={
        "Bug Reports": "https://github.com/t3llscode/dict-help/issues",
        "Source": "https://github.com/t3llscode/dict-help",
    },
)
