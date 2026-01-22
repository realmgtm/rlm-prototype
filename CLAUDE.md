# CLAUDE.md - AI Assistant Guide for rlm-prototype

**Last Updated**: 2026-01-22
**Repository**: realmgtm/rlm-prototype

This document provides comprehensive guidance for AI assistants (like Claude) working on this codebase. It outlines the project structure, development workflows, conventions, and best practices.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Repository Structure](#repository-structure)
3. [Development Workflow](#development-workflow)
4. [Git Conventions](#git-conventions)
5. [Code Conventions](#code-conventions)
6. [Testing Guidelines](#testing-guidelines)
7. [Documentation Standards](#documentation-standards)
8. [AI Assistant Guidelines](#ai-assistant-guidelines)
9. [Common Tasks](#common-tasks)
10. [Troubleshooting](#troubleshooting)

---

## Project Overview

### Purpose
This repository contains a Reinforcement Learning Model (RLM) prototype implementation based on research from an arXiv paper. The project is in its early stages and will evolve as the prototype is developed.

### Key Objectives
- Implement core RLM algorithms and architectures
- Validate theoretical concepts from the research paper
- Create a modular, extensible framework for experimentation
- Maintain clear documentation for reproducibility

### Current Status
- **Stage**: Initial setup and planning
- **Primary Focus**: Establishing project structure and core components

---

## Repository Structure

### Current Structure
```
rlm-prototype/
├── README.md           # Project overview and basic information
└── CLAUDE.md          # This file - AI assistant guide
```

### Expected Future Structure
As the project develops, the repository will likely follow this structure:

```
rlm-prototype/
├── README.md                  # Project overview
├── CLAUDE.md                  # AI assistant guide
├── LICENSE                    # Project license
├── .gitignore                 # Git ignore patterns
├── requirements.txt           # Python dependencies (if Python)
├── package.json              # Node dependencies (if Node.js)
├── pyproject.toml            # Python project config (if using Poetry/modern setup)
│
├── docs/                      # Documentation
│   ├── architecture.md        # System architecture
│   ├── api.md                # API documentation
│   └── research-notes.md     # Research paper implementation notes
│
├── src/                      # Source code
│   ├── models/               # RLM model implementations
│   ├── agents/               # Agent implementations
│   ├── environments/         # Environment definitions
│   ├── training/             # Training loops and utilities
│   ├── evaluation/           # Evaluation metrics and tools
│   └── utils/                # Utility functions
│
├── tests/                    # Test suite
│   ├── unit/                 # Unit tests
│   ├── integration/          # Integration tests
│   └── fixtures/             # Test fixtures and data
│
├── experiments/              # Experiment configurations and results
│   ├── configs/              # Experiment configurations
│   └── results/              # Experiment results (gitignored)
│
├── notebooks/                # Jupyter notebooks for exploration
│
└── scripts/                  # Utility scripts
    ├── setup.sh              # Environment setup
    ├── train.sh              # Training script
    └── evaluate.sh           # Evaluation script
```

---

## Development Workflow

### Branch Strategy

**Main Branch**: `main` (or `master`)
- Protected branch
- Contains stable, tested code
- All changes must go through pull requests

**Feature Branches**: `claude/claude-md-<session-id>`
- All AI assistant work happens on feature branches
- Branch names MUST start with `claude/`
- Session ID ensures uniqueness and traceability
- Example: `claude/claude-md-mkpeibanv2gh9wug-m6ebb`

### Development Process

1. **Start**: Always work on the designated feature branch
2. **Develop**: Make incremental, logical commits
3. **Test**: Ensure all tests pass before pushing
4. **Document**: Update relevant documentation
5. **Push**: Push to the feature branch
6. **PR**: Create a pull request for review

### Commit Guidelines

Follow conventional commit format:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `refactor`: Code refactoring
- `test`: Test additions or modifications
- `chore`: Maintenance tasks
- `perf`: Performance improvements

**Examples**:
```
feat(model): implement basic RLM architecture

- Add neural network backbone
- Implement forward pass
- Add model configuration

Relates to arXiv paper section 3.2
```

```
fix(training): correct gradient accumulation logic

The previous implementation was accumulating gradients
incorrectly, leading to unstable training.
```

---

## Git Conventions

### Pushing Changes

**Critical**: Always use the `-u` flag when pushing:
```bash
git push -u origin <branch-name>
```

**Branch Naming Requirements**:
- Branch MUST start with `claude/`
- Branch MUST end with the matching session ID
- Failure to follow this will result in 403 errors

**Network Resilience**:
- If push fails due to network errors, retry up to 4 times
- Use exponential backoff: 2s, 4s, 8s, 16s

### Fetching and Pulling

Prefer specific branch operations:
```bash
git fetch origin <branch-name>
git pull origin <branch-name>
```

Apply same retry logic for network failures.

### Pull Request Guidelines

**PR Title**: Clear, descriptive, follows conventional commit format
```
feat: implement RLM core training loop
```

**PR Description Template**:
```markdown
## Summary
Brief description of changes (1-3 bullet points)

## Changes Made
- Detailed list of modifications
- Why each change was necessary

## Testing
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual testing completed

## Related Issues
Closes #<issue-number>

## Additional Notes
Any context reviewers should know
```

---

## Code Conventions

### General Principles

1. **Simplicity First**: Avoid over-engineering
2. **Explicit is Better**: Clear code over clever code
3. **DRY Principle**: Don't repeat yourself, but don't abstract prematurely
4. **YAGNI**: You aren't gonna need it - build what's needed now
5. **Single Responsibility**: Each module/function should do one thing well

### Language-Specific Guidelines

#### Python (if applicable)
- Follow PEP 8 style guide
- Use type hints for function signatures
- Maximum line length: 100 characters
- Use docstrings for all public functions/classes
- Prefer `pathlib` over `os.path`
- Use f-strings for string formatting

```python
from typing import List, Optional
import numpy as np

def train_model(
    model: RLMModel,
    data: np.ndarray,
    epochs: int = 100,
    learning_rate: float = 0.001
) -> dict:
    """
    Train the RLM model on provided data.

    Args:
        model: The RLM model instance to train
        data: Training data as numpy array
        epochs: Number of training epochs
        learning_rate: Learning rate for optimization

    Returns:
        Dictionary containing training metrics
    """
    # Implementation
    pass
```

#### JavaScript/TypeScript (if applicable)
- Use ES6+ features
- Prefer `const` over `let`, avoid `var`
- Use async/await over raw promises
- Follow Airbnb style guide
- Use TypeScript for type safety

```typescript
interface TrainingConfig {
  epochs: number;
  learningRate: number;
  batchSize: number;
}

async function trainModel(
  model: RLMModel,
  config: TrainingConfig
): Promise<TrainingMetrics> {
  // Implementation
}
```

### Naming Conventions

- **Variables**: `snake_case` (Python) or `camelCase` (JavaScript)
- **Constants**: `UPPER_SNAKE_CASE`
- **Classes**: `PascalCase`
- **Functions**: `snake_case` (Python) or `camelCase` (JavaScript)
- **Files**: `snake_case.py` or `kebab-case.js`
- **Directories**: `lowercase` or `kebab-case`

### Error Handling

- Be defensive at system boundaries (user input, external APIs)
- Trust internal code and avoid unnecessary validation
- Use specific exception types
- Include helpful error messages
- Log errors appropriately

```python
# Good
def load_config(path: str) -> dict:
    if not Path(path).exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    try:
        with open(path) as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in config file: {e}")

# Avoid over-engineering
def internal_calculation(x: int) -> int:
    # No need to validate x is positive if we control all callers
    return x * 2
```

---

## Testing Guidelines

### Test Structure

```
tests/
├── unit/              # Fast, isolated tests
├── integration/       # Tests involving multiple components
└── fixtures/          # Shared test data
```

### Testing Principles

1. **Fast**: Tests should run quickly
2. **Isolated**: Tests shouldn't depend on each other
3. **Repeatable**: Same input = same output
4. **Self-Validating**: Clear pass/fail
5. **Timely**: Write tests as you write code

### Test Naming

Be descriptive about what's being tested:

```python
def test_model_forward_pass_returns_correct_shape():
    """Test that model forward pass returns expected tensor shape."""
    pass

def test_training_loop_handles_empty_dataset():
    """Test that training loop raises error on empty dataset."""
    pass
```

### Coverage Goals

- Aim for >80% code coverage
- 100% coverage for critical paths
- Don't test third-party libraries
- Focus on business logic

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/unit/test_model.py

# Run with coverage
pytest --cov=src --cov-report=html

# Run integration tests only
pytest tests/integration/
```

---

## Documentation Standards

### Code Documentation

**Docstrings**: Required for all public functions, classes, and modules

```python
def calculate_reward(
    state: np.ndarray,
    action: int,
    next_state: np.ndarray
) -> float:
    """
    Calculate reward for state-action transition.

    Implements the reward function described in the arXiv paper
    section 4.1. The reward is based on the distance to the goal
    state and action efficiency.

    Args:
        state: Current state representation (shape: [state_dim])
        action: Action taken (integer in [0, num_actions))
        next_state: Resulting state (shape: [state_dim])

    Returns:
        Scalar reward value

    Raises:
        ValueError: If action is out of valid range

    Example:
        >>> state = np.array([1, 2, 3])
        >>> reward = calculate_reward(state, 0, state)
        >>> print(reward)
        0.5
    """
    pass
```

**Inline Comments**: Use sparingly, only when logic isn't self-evident

```python
# Good - explains why, not what
# Using float32 instead of float64 for GPU memory efficiency
weights = np.array(data, dtype=np.float32)

# Avoid - obvious from code
# Increment counter
counter += 1
```

### README Updates

Keep README.md updated with:
- Project purpose and goals
- Installation instructions
- Quick start guide
- Links to detailed documentation
- Citation information for research paper

### Architecture Documentation

Maintain `docs/architecture.md` covering:
- System design overview
- Component interactions
- Data flow diagrams
- Design decisions and rationale

---

## AI Assistant Guidelines

### Before Making Changes

1. **Read First**: Always read existing code before modifying
2. **Understand Context**: Review related files and documentation
3. **Plan Approach**: Use TodoWrite tool to plan multi-step tasks
4. **Ask Questions**: Use AskUserQuestion when requirements are unclear

### During Development

1. **Incremental Progress**: Make small, logical commits
2. **Test Continuously**: Verify changes as you go
3. **Update Todos**: Mark tasks as in_progress/completed in real-time
4. **Stay Focused**: Implement exactly what's requested, avoid scope creep

### Code Modification Principles

**DO**:
- Read files before editing
- Make minimal, targeted changes
- Fix issues you introduce immediately
- Update relevant tests and documentation
- Use appropriate tools (Read/Edit/Write, not bash commands)

**DON'T**:
- Make changes to unread code
- Add unrequested features
- Over-engineer solutions
- Refactor unrelated code
- Add unnecessary error handling
- Create premature abstractions

### Security Awareness

Watch for and prevent:
- Command injection vulnerabilities
- SQL injection (if using databases)
- XSS vulnerabilities (if web-facing)
- Insecure deserialization
- Hardcoded secrets/credentials
- Insufficient input validation at boundaries

### Communication Style

- Be concise and technical
- Avoid unnecessary emojis
- Focus on facts over validation
- Admit uncertainty when appropriate
- Provide file:line references for code locations

Example:
```
I've implemented the training loop in src/training/trainer.py:45.
The gradient accumulation is handled in src/training/trainer.py:78.
```

---

## Common Tasks

### Setting Up Development Environment

```bash
# Clone repository
git clone <repo-url>
cd rlm-prototype

# Create virtual environment (Python example)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Development dependencies

# Run tests to verify setup
pytest
```

### Adding a New Feature

1. Create todo list with TodoWrite
2. Read relevant existing code
3. Implement changes incrementally
4. Add/update tests
5. Update documentation
6. Commit with descriptive message
7. Push to feature branch

### Running Experiments

```bash
# Train model with config
python scripts/train.py --config experiments/configs/baseline.yaml

# Evaluate model
python scripts/evaluate.py --checkpoint checkpoints/model_best.pt

# View results
tensorboard --logdir experiments/results/
```

### Debugging Issues

1. Check error messages carefully
2. Review recent changes with `git diff`
3. Run relevant tests: `pytest tests/unit/test_<module>.py`
4. Add debug logging if needed
5. Use debugger for complex issues: `python -m pdb script.py`

---

## Troubleshooting

### Git Push Failures

**403 Error**:
- Verify branch name starts with `claude/`
- Ensure branch name ends with correct session ID
- Check git remote configuration

**Network Errors**:
- Retry with exponential backoff (2s, 4s, 8s, 16s)
- Check network connectivity
- Verify proxy settings if applicable

### Test Failures

1. Read error message completely
2. Run failing test in isolation
3. Check if recent changes introduced the issue
4. Review test expectations vs actual behavior
5. Fix root cause, don't modify tests to pass

### Import Errors

- Verify dependencies are installed
- Check Python path configuration
- Ensure modules are properly structured with `__init__.py`
- Look for circular imports

### Performance Issues

- Profile code to identify bottlenecks
- Check for unnecessary computations in loops
- Verify efficient data structures are used
- Consider vectorization for numerical operations
- Use appropriate batch sizes for training

---

## Project-Specific Notes

### Research Paper Implementation

- Refer to the arXiv paper for algorithm details
- Document deviations from paper in code comments
- Note any hyperparameter differences in configs
- Track experimental results for comparison with paper

### Experiment Tracking

- Use consistent naming for experiments
- Version control configuration files
- Don't commit large result files (add to .gitignore)
- Document interesting findings in `docs/research-notes.md`

### Performance Considerations

- RLM training can be computationally intensive
- Profile code regularly to identify bottlenecks
- Consider GPU acceleration where applicable
- Implement checkpointing for long training runs

---

## Appendix

### Useful Commands

```bash
# Git
git status                          # Check working directory status
git log --oneline --graph -10       # View commit history
git diff                            # See unstaged changes
git diff --staged                   # See staged changes

# Testing
pytest -v                           # Verbose test output
pytest -k "test_model"              # Run tests matching pattern
pytest --lf                         # Run last failed tests
pytest --pdb                        # Drop into debugger on failure

# Code Quality
black .                             # Format Python code
pylint src/                         # Lint Python code
mypy src/                           # Type check Python code
```

### Resources

- **Project Repository**: https://github.com/realmgtm/rlm-prototype
- **arXiv Paper**: [Link to be added]
- **Documentation**: `docs/` directory
- **Issue Tracker**: GitHub Issues

### Contact

For questions or clarifications, please:
1. Check this CLAUDE.md file
2. Review existing documentation in `docs/`
3. Check GitHub issues for similar questions
4. Create a new GitHub issue if needed

---

**Note**: This document is living documentation and should be updated as the project evolves. When significant changes are made to the project structure, conventions, or workflow, update this file accordingly.
