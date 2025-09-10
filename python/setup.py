from setuptools import setup, find_packages

setup(
    name="orglib",
    version="0.1.0",
    description="Shared library for organization projects",
    author="TestOrg11233465",
    author_email="dev@testorg11233465.com",
    packages=find_packages(),
    install_requires=[
        "pydantic>=1.8.0",
        "sqlalchemy>=1.4.0",
        "fastapi>=0.68.0",
        "python-jose>=3.3.0",
        "passlib>=1.7.4",
    ],
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
    ],
)
