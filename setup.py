from setuptools import setup, find_packages

setup(
    name="mimo-multi-agent",
    version="1.0.0",
    description="Enterprise Multi-Agent Orchestration Platform powered by MiMo LLM",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="hoymanZXZX",
    url="https://github.com/hoymanZXZX/mimo-multi-agent",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.10",
    install_requires=[
        "asyncio-mqtt>=0.16.0",
        "pydantic>=2.0",
        "rich>=13.0",
        "click>=8.0",
        "uvicorn>=0.23.0",
        "fastapi>=0.100.0",
    ],
    extras_require={
        "dev": ["pytest>=7.0", "pytest-asyncio>=0.21", "ruff>=0.1.0"],
    },
    entry_points={
        "console_scripts": [
            "mimo-agent=mimo_multi_agent.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    keywords=["ai", "multi-agent", "orchestration", "mimo", "xiaomi", "llm"],
)
