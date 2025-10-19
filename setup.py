from setuptools import setup, find_packages

setup(
    name="sensor-data-logger",
    version="0.1.0",
    description="A simple sensor data logger project",
    author="Your Name",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "pandas",
        "matplotlib",
    ],
    python_requires=">=3.8",
)
