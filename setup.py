from setuptools import setup, find_packages

setup(
    name="immunocheck",
    version="0.1.0",
    description="Free API client for VHH nanobody immunogenicity & developability assessment",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="JFInnova",
    author_email="fsalinas@jfinnova.es",
    url="https://github.com/salinas2000/immunocheck",
    project_urls={
        "Documentation": "https://api.jfinnova.es/docs",
        "Landing Page": "https://jfinnova.es/immunocheck",
        "Bug Tracker": "https://github.com/salinas2000/immunocheck/issues",
    },
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=["requests>=2.25.0"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering :: Bio-Informatics",
        "Topic :: Scientific/Engineering :: Medical Science Apps.",
    ],
    keywords=[
        "nanobody", "VHH", "immunogenicity", "developability",
        "MHC-II", "epitope", "humanization", "antibody",
        "bioinformatics", "biotherapeutics",
    ],
)
