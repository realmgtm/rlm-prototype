"""
Main RLM (Recursive Language Model) class implementing the execution loop.
Based on the paper "Recursive Language Models" (arXiv:2512.24601).
"""

import os
from dataclasses import dataclass, field
from typing import Callable, Optional

from .parser import parse_response, ParsedResponse
from .prompts import SYSTEM_PROMPT, SUB_LLM_PROMPT
from .repl import REPLEnvironment


@dataclass
class RLMConfig:
    """Configuration for RLM execution."""

    max_iterations: int = 20
    max_output_chars: int = 10000
    verbose: bool = True
    sub_model: Optional[str] = None  # Model for llm_query, defaults to same model


@dataclass
class ExecutionStep:
    """Record of a single execution step."""

    iteration: int
    llm_response: str
    code_blocks: list[str]
    execution_output: str
    terminated: bool
    final_answer: Optional[str] = None


@dataclass
class RLMResult:
    """Result of an RLM execution."""

    answer: Optional[str]
    success: bool
    iterations: int
    steps: list[ExecutionStep] = field(default_factory=list)
    error: Optional[str] = None


class RLM:
    """
    Recursive Language Model implementation.

    Implements the execution loop that:
    1. Sends system prompt + context metadata to LLM
    2. Parses code blocks from LLM response
    3. Executes code in persistent REPL with context + llm_query
    4. Feeds output back to LLM
    5. Iterates until FINAL() is called or max iterations reached
    """

    def __init__(
        self,
        llm_fn: Callable[[list[dict]], str],
        config: Optional[RLMConfig] = None,
        sub_llm_fn: Optional[Callable[[str], str]] = None,
    ):
        """
        Initialize the RLM.

        Args:
            llm_fn: Function that takes messages list and returns LLM response
                   Signature: (messages: list[dict]) -> str
            config: RLM configuration
            sub_llm_fn: Optional separate function for llm_query calls
                       If not provided, uses a simple wrapper around llm_fn
        """
        self.llm_fn = llm_fn
        self.config = config or RLMConfig()
        self.sub_llm_fn = sub_llm_fn

    def _create_llm_query_fn(self) -> Callable[[str], str]:
        """Create the llm_query function to inject into the REPL."""

        def llm_query(prompt: str) -> str:
            """Query a sub-LLM with the given prompt."""
            if self.sub_llm_fn:
                return self.sub_llm_fn(prompt)

            # Use the main LLM with a simple prompt
            messages = [
                {"role": "user", "content": prompt}
            ]
            return self.llm_fn(messages)

        return llm_query

    def _build_initial_messages(self, context: str, query: str) -> list[dict]:
        """Build the initial message list for the LLM."""
        context_info = f"""
## Context Information
- Context length: {len(context):,} characters
- Context lines: {context.count(chr(10)) + 1:,}
- First 500 chars preview:
{context[:500]}{'...' if len(context) > 500 else ''}

## Your Task
{query}

Begin by examining the context structure in the REPL, then develop a strategy to answer the query.
"""

        return [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": context_info},
        ]

    def _build_continuation_message(
        self,
        code_blocks: list[str],
        execution_output: str,
        namespace_summary: dict[str, str],
    ) -> str:
        """Build the message for continuing execution after code runs."""
        code_summary = "\n\n".join([f"```python\n{code}\n```" for code in code_blocks])

        vars_summary = ""
        if namespace_summary:
            vars_summary = "\n## Current Variables\n"
            for name, info in namespace_summary.items():
                vars_summary += f"- `{name}`: {info}\n"

        return f"""## Code Executed
{code_summary}

## Execution Output
```
{execution_output if execution_output else "(no output)"}
```
{vars_summary}
Continue analyzing the context or call FINAL(answer) when ready."""

    def completion(self, context: str, query: str) -> RLMResult:
        """
        Execute an RLM completion.

        Args:
            context: The full context to analyze
            query: The question/task to answer

        Returns:
            RLMResult with the answer and execution details
        """
        # Initialize REPL environment
        llm_query_fn = self._create_llm_query_fn()
        repl = REPLEnvironment(
            context=context,
            llm_query_fn=llm_query_fn,
            max_output_chars=self.config.max_output_chars,
        )

        # Build initial messages
        messages = self._build_initial_messages(context, query)
        steps: list[ExecutionStep] = []

        if self.config.verbose:
            print(f"[RLM] Starting execution with {len(context):,} char context")
            print(f"[RLM] Query: {query[:100]}{'...' if len(query) > 100 else ''}")

        for iteration in range(self.config.max_iterations):
            if self.config.verbose:
                print(f"\n[RLM] Iteration {iteration + 1}/{self.config.max_iterations}")

            # Get LLM response
            try:
                response = self.llm_fn(messages)
            except Exception as e:
                return RLMResult(
                    answer=None,
                    success=False,
                    iterations=iteration + 1,
                    steps=steps,
                    error=f"LLM call failed: {str(e)}",
                )

            # Parse response
            parsed = parse_response(response)

            if self.config.verbose:
                print(f"[RLM] Response: {len(response)} chars, {len(parsed.code_blocks)} code blocks")

            # Check for direct FINAL in response text (not in code)
            if parsed.final_answer and not parsed.final_answer.startswith("__EVAL__:"):
                step = ExecutionStep(
                    iteration=iteration + 1,
                    llm_response=response,
                    code_blocks=parsed.code_blocks,
                    execution_output="",
                    terminated=True,
                    final_answer=parsed.final_answer,
                )
                steps.append(step)

                if self.config.verbose:
                    print(f"[RLM] FINAL answer received (direct)")

                return RLMResult(
                    answer=parsed.final_answer,
                    success=True,
                    iterations=iteration + 1,
                    steps=steps,
                )

            # Execute code blocks if present
            execution_output = ""
            terminated = False
            final_answer = None

            if parsed.code_blocks:
                combined_code = "\n\n".join(parsed.code_blocks)

                if self.config.verbose:
                    print(f"[RLM] Executing {len(combined_code)} chars of code...")

                execution_output, terminated, final_answer = repl.execute(combined_code)

                if self.config.verbose:
                    preview = execution_output[:200] if execution_output else "(no output)"
                    print(f"[RLM] Output: {preview}{'...' if len(execution_output) > 200 else ''}")

            # Record step
            step = ExecutionStep(
                iteration=iteration + 1,
                llm_response=response,
                code_blocks=parsed.code_blocks,
                execution_output=execution_output,
                terminated=terminated,
                final_answer=final_answer,
            )
            steps.append(step)

            # Check for termination
            if terminated:
                if self.config.verbose:
                    print(f"[RLM] FINAL answer received (via code)")

                return RLMResult(
                    answer=final_answer,
                    success=True,
                    iterations=iteration + 1,
                    steps=steps,
                )

            # Add assistant response and execution result to messages
            messages.append({"role": "assistant", "content": response})

            continuation = self._build_continuation_message(
                parsed.code_blocks,
                execution_output,
                repl.get_namespace_summary(),
            )
            messages.append({"role": "user", "content": continuation})

        # Max iterations reached
        if self.config.verbose:
            print(f"[RLM] Max iterations ({self.config.max_iterations}) reached")

        return RLMResult(
            answer=None,
            success=False,
            iterations=self.config.max_iterations,
            steps=steps,
            error=f"Max iterations ({self.config.max_iterations}) reached without FINAL()",
        )


def create_anthropic_llm_fn(
    model: str = "claude-sonnet-4-20250514",
    api_key: Optional[str] = None,
) -> Callable[[list[dict]], str]:
    """
    Create an LLM function using the Anthropic API.

    Args:
        model: Model name to use
        api_key: API key (uses ANTHROPIC_API_KEY env var if not provided)

    Returns:
        Function that takes messages and returns response text
    """
    try:
        import anthropic
    except ImportError:
        raise ImportError("Please install anthropic: pip install anthropic")

    client = anthropic.Anthropic(api_key=api_key or os.getenv("ANTHROPIC_API_KEY"))

    def llm_fn(messages: list[dict]) -> str:
        # Separate system message from others
        system = None
        user_messages = []

        for msg in messages:
            if msg["role"] == "system":
                system = msg["content"]
            else:
                user_messages.append(msg)

        response = client.messages.create(
            model=model,
            max_tokens=8192,
            system=system or "",
            messages=user_messages,
        )

        return response.content[0].text

    return llm_fn


def create_openai_llm_fn(
    model: str = "gpt-4o",
    api_key: Optional[str] = None,
) -> Callable[[list[dict]], str]:
    """
    Create an LLM function using the OpenAI API.

    Args:
        model: Model name to use
        api_key: API key (uses OPENAI_API_KEY env var if not provided)

    Returns:
        Function that takes messages and returns response text
    """
    try:
        import openai
    except ImportError:
        raise ImportError("Please install openai: pip install openai")

    client = openai.OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))

    def llm_fn(messages: list[dict]) -> str:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=8192,
        )

        return response.choices[0].message.content

    return llm_fn
