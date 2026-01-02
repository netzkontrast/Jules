from setuptools import setup, find_packages

setup(
    name="arc-flow",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "click",
        "jinja2",
        "pyyaml",
        "rich",
        "toml",
    ],
    entry_points={
        "console_scripts": [
            "arc=arc_flow.main:cli",
        ],
    },
)
