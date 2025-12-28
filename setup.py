from setuptools import setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="yx",
    version="0.1.0",
    author="YX Team",
    description="YX - Your eXtensions organizer: A CLI tool to organize files",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/hyx1203/yx",
    py_modules=["yx"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Environment :: Console",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Utilities",
    ],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "yx=yx:main",
        ],
    },
)
