from setuptools import setup, find_packages

setup(
    name="movie-recommendation-system",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "numpy",
        "scikit-learn",
        "streamlit"
    ],
)
