# Contributing to MiMo Multi-Agent System

Thanks for your interest in contributing! 🐝

## How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-agent`)
3. Make your changes
4. Add tests for new agent types
5. Submit a Pull Request

## Development Setup

```bash
git clone https://github.com/hoymanZXZX/mimo-multi-agent.git
cd mimo-multi-agent
pip install -e ".[dev]"
pytest tests/
```

## Adding New Agent Types

1. Create a new file in `src/agents/`
2. Inherit from `BaseAgent`
3. Register in the agent registry
4. Add tests in `tests/agents/`

## Code Style

- Python 3.10+
- Type hints required
- Docstrings for all public methods
- Max line length: 100

Made with ❤️
