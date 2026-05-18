"""
EduGPT — Package Setup
"""
from pathlib import Path

from setuptools import find_namespace_packages, setup

# Load packages from requirements.txt
BASE_DIR = Path(__file__).parent
with open(Path(BASE_DIR, "requirements.txt")) as file:
    required_packages = [ln.strip() for ln in file.readlines()]

# Define package
setup(
    name="EduGPT",
    version="1.0.0",
    description="AI-Powered Personal Instructor using Multi-Agent LLMs and LangChain",
    long_description=(BASE_DIR / "README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    author="Wajiz",
    author_email="wajiz.pk@gmail.com",
    url="https://github.com/wajiz/EduGPT",
    python_requires=">=3.10",
    packages=find_namespace_packages(),
    install_requires=required_packages,
    extras_require={
        "dev": ["pre-commit==2.19.0"],
    },
    classifiers=[
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Education",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    keywords="AI education LangChain OpenAI GPT instructor syllabus LLM agent",
)
