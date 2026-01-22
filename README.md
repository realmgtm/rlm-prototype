# RLM Prototype

A Recursive Language Model (RLM) prototype implementation based on the paper ["Recursive Language Models"](https://arxiv.org/abs/2512.24601) by Zhang, Kraska, and Khattab.

## Overview

RLMs enable language models to process arbitrarily long contexts by:
1. Treating the input context as a variable in a Python REPL environment
2. Allowing the LLM to programmatically examine, decompose, and analyze the context
3. Providing `llm_query()` for recursive sub-LLM calls on context chunks
4. Iterating until `FINAL(answer)` is called

This prototype implements the core execution loop described in the paper.

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         RLM                                  │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                  Execution Loop                      │    │
│  │  1. Send system prompt + context metadata to LLM    │    │
│  │  2. Parse code blocks from LLM response             │    │
│  │  3. Execute code in persistent REPL                 │    │
│  │  4. Feed output back to LLM                         │    │
│  │  5. Repeat until FINAL() or max iterations          │    │
│  └─────────────────────────────────────────────────────┘    │
│                            │                                 │
│  ┌─────────────────────────▼───────────────────────────┐    │
│  │              REPL Environment                        │    │
│  │  • context: str (the full input context)            │    │
│  │  • llm_query(prompt) -> str (recursive LLM calls)   │    │
│  │  • FINAL(answer) (terminate and return)             │    │
│  │  • FINAL_VAR(var_name) (return variable value)      │    │
│  │  • Python builtins + re, json, collections          │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

## Installation

```bash
# Clone the repository
git clone https://github.com/realmgtm/rlm-prototype.git
cd rlm-prototype

# Install dependencies
pip install -r requirements.txt

# Or install as a package
pip install -e .
```

## Quick Start

```python
from rlm import RLM, RLMConfig, create_anthropic_llm_fn

# Create LLM function
llm_fn = create_anthropic_llm_fn(model="claude-sonnet-4-20250514")

# Create RLM instance
rlm = RLM(llm_fn=llm_fn, config=RLMConfig(verbose=True))

# Run analysis on long context
context = "... your long document here ..."
query = "What are the key findings?"

result = rlm.completion(context=context, query=query)
print(result.answer)
```

## Demo: Mining Incident Analysis

The repository includes a demo with a sample coal mining operations report:

```bash
# Set your API key
export ANTHROPIC_API_KEY=your_key

# Run the demo
python examples/demo.py

# Use a specific query
python examples/demo.py --query "What caused the shearer stoppages?"

# List sample queries
python examples/demo.py --list-queries

# Use OpenAI instead
export OPENAI_API_KEY=your_key
python examples/demo.py --provider openai
```

### Sample Queries

1. "What were the common patterns in the 48-72 hours before the unplanned shearer stoppages at Site A?"
2. "Have any sites seen intermittent current spikes on ranging arms in thin seam sections? What fixed it?"
3. "Flag any shifts where hydraulic pressures exceeded OEM limits or violated maintenance intervals."

## How It Works

### System Prompt (based on Appendix D)

The LLM receives a system prompt explaining:
- The `context` variable containing the full input
- How to use Python code to examine the context
- The `llm_query()` function for semantic analysis
- The `FINAL()` function to return the answer

### Execution Loop

1. **Initial Message**: Send system prompt + context metadata (length, preview) + query
2. **LLM Response**: Model generates reasoning + Python code blocks
3. **Code Parsing**: Extract ```python blocks from response
4. **REPL Execution**: Run code in persistent environment with injected functions
5. **Output Capture**: Capture stdout/stderr, truncate if needed
6. **Continuation**: Feed execution output back to LLM
7. **Termination**: When `FINAL(answer)` is called, return the answer

### REPL Environment

The persistent Python environment provides:
- `context`: The full input context as a string
- `llm_query(prompt)`: Call sub-LLM for semantic analysis
- `FINAL(answer)`: Terminate and return answer
- `FINAL_VAR(var_name)`: Return value of a variable
- Standard library: `re`, `json`, `collections`

## API Reference

### RLM Class

```python
class RLM:
    def __init__(
        self,
        llm_fn: Callable[[list[dict]], str],  # Function to call LLM
        config: RLMConfig | None = None,       # Configuration
        sub_llm_fn: Callable[[str], str] | None = None,  # For llm_query
    ): ...

    def completion(
        self,
        context: str,  # The context to analyze
        query: str,    # The question to answer
    ) -> RLMResult: ...
```

### RLMConfig

```python
@dataclass
class RLMConfig:
    max_iterations: int = 20      # Maximum execution iterations
    max_output_chars: int = 10000 # Truncate output beyond this
    verbose: bool = True          # Print progress messages
    sub_model: str | None = None  # Model for llm_query calls
```

### RLMResult

```python
@dataclass
class RLMResult:
    answer: str | None      # The final answer
    success: bool           # Whether execution succeeded
    iterations: int         # Number of iterations used
    steps: list[ExecutionStep]  # Execution history
    error: str | None       # Error message if failed
```

## Use Cases for Mining Operations

Based on the paper's framework, RLM is well-suited for:

### Failure Forensics
Correlate months of sensor data, maintenance logs, and shift notes to find root causes of equipment failures.

### Cross-Site Knowledge
Surface solutions buried across sites by searching through historical data from multiple locations.

### Compliance Correlation
Cross-reference OEM specs, regulations, and operational data to flag violations automatically.

## References

- Paper: [Recursive Language Models](https://arxiv.org/abs/2512.24601) (arXiv:2512.24601)
- Authors: Alex L. Zhang, Tim Kraska, Omar Khattab
- Official Implementation: [github.com/alexzhang13/rlm](https://github.com/alexzhang13/rlm)

## License

MIT License
