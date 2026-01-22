"""
RLM - Recursive Language Model Prototype

Based on the paper "Recursive Language Models" (arXiv:2512.24601)
by Zhang, Kraska, and Khattab.

This implementation provides:
- Execution loop that parses code blocks from LLM responses
- Persistent REPL environment with context and llm_query injection
- FINAL() and FINAL_VAR() termination functions
- Support for Anthropic and OpenAI APIs
"""

from .rlm import (
    RLM,
    RLMConfig,
    RLMResult,
    ExecutionStep,
    create_anthropic_llm_fn,
    create_openai_llm_fn,
)
from .repl import REPLEnvironment, TerminationSignal
from .parser import parse_response, ParsedResponse
from .prompts import SYSTEM_PROMPT, SUB_LLM_PROMPT

__version__ = "0.1.0"
__all__ = [
    "RLM",
    "RLMConfig",
    "RLMResult",
    "ExecutionStep",
    "create_anthropic_llm_fn",
    "create_openai_llm_fn",
    "REPLEnvironment",
    "TerminationSignal",
    "parse_response",
    "ParsedResponse",
    "SYSTEM_PROMPT",
    "SUB_LLM_PROMPT",
]
