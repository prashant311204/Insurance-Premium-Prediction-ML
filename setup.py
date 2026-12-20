from pathlib import Path

from setuptools import find_packages, setup


ROOT_DIR = Path(__file__).resolve().parent
REQUIREMENTS_FILE = ROOT_DIR / "requirements.txt"
requirements = [
    line.strip()
    for line in REQUIREMENTS_FILE.read_text(encoding="utf-8").splitlines()
    if line.strip() and not line.lstrip().startswith("#")
]

setup(
    name="insurance_premium_prediction",
    version="1.0.0",
    author="Vishal Kumar Puri",
    author_email="vpuri4055@gmail.com",
    description="End-to-End Insurance Premium Prediction ML Pipeline using FastAPI and Streamlit",
    packages=find_packages(),
    install_requires=requirements,
    python_requires=">=3.10",
)
