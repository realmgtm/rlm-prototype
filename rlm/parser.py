"""
Code block parser for RLM responses.
Extracts Python code blocks and FINAL/FINAL_VAR calls from LLM outputs.
"""

import re
from dataclasses import dataclass
from typing import Optional


@dataclass
class ParsedResponse:
    """Represents a parsed LLM response."""

    text: str
    code_blocks: list[str]
    final_answer: Optional[str] = None
    final_var: Optional[str] = None

    @property
    def has_termination(self) -> bool:
        """Check if response contains a termination signal."""
        return self.final_answer is not None or self.final_var is not None

    @property
    def has_code(self) -> bool:
        """Check if response contains executable code."""
        return len(self.code_blocks) > 0


def extract_code_blocks(text: str) -> list[str]:
    """
    Extract Python code blocks from markdown-formatted text.

    Supports:
    - ```python ... ```
    - ```py ... ```
    - ``` ... ``` (unmarked blocks treated as Python)
    """
    patterns = [
        r'```python\s*\n(.*?)```',
        r'```py\s*\n(.*?)```',
        r'```\s*\n(.*?)```',
    ]

    code_blocks = []
    for pattern in patterns:
        matches = re.findall(pattern, text, re.DOTALL | re.IGNORECASE)
        code_blocks.extend(matches)

    # Deduplicate while preserving order
    seen = set()
    unique_blocks = []
    for block in code_blocks:
        block_stripped = block.strip()
        if block_stripped and block_stripped not in seen:
            seen.add(block_stripped)
            unique_blocks.append(block_stripped)

    return unique_blocks


def extract_final_answer(text: str) -> Optional[str]:
    """
    Extract FINAL(answer) from text.

    Supports:
    - FINAL("answer")
    - FINAL('answer')
    - FINAL(variable) - returns variable name for later resolution
    """
    # Match FINAL with string argument
    string_patterns = [
        r'FINAL\s*\(\s*"([^"]*?)"\s*\)',
        r"FINAL\s*\(\s*'([^']*?)'\s*\)",
        r'FINAL\s*\(\s*"""(.*?)"""\s*\)',
        r"FINAL\s*\(\s*'''(.*?)'''\s*\)",
    ]

    for pattern in string_patterns:
        match = re.search(pattern, text, re.DOTALL)
        if match:
            return match.group(1)

    # Match FINAL with bare argument (variable or expression)
    bare_pattern = r'FINAL\s*\(\s*([^)]+?)\s*\)'
    match = re.search(bare_pattern, text)
    if match:
        arg = match.group(1).strip()
        # Check if it looks like a string literal
        if (arg.startswith('"') and arg.endswith('"')) or \
           (arg.startswith("'") and arg.endswith("'")):
            return arg[1:-1]
        # Return the raw expression for evaluation
        return f"__EVAL__:{arg}"

    return None


def extract_final_var(text: str) -> Optional[str]:
    """
    Extract FINAL_VAR(variable_name) from text.
    Returns the variable name to be resolved in the REPL.
    """
    patterns = [
        r'FINAL_VAR\s*\(\s*"([^"]+?)"\s*\)',
        r"FINAL_VAR\s*\(\s*'([^']+?)'\s*\)",
        r'FINAL_VAR\s*\(\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\)',
    ]

    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(1)

    return None


def parse_response(text: str) -> ParsedResponse:
    """
    Parse an LLM response to extract code blocks and termination signals.
    """
    code_blocks = extract_code_blocks(text)
    final_answer = extract_final_answer(text)
    final_var = extract_final_var(text)

    return ParsedResponse(
        text=text,
        code_blocks=code_blocks,
        final_answer=final_answer,
        final_var=final_var,
    )
