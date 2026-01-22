"""
Persistent REPL environment for RLM execution.
Provides context variable and llm_query function injection.
"""

import io
import sys
import traceback
from typing import Any, Callable, Optional


class TerminationSignal(Exception):
    """Raised when FINAL() or FINAL_VAR() is called."""

    def __init__(self, answer: str, is_var: bool = False):
        self.answer = answer
        self.is_var = is_var
        super().__init__(f"Termination: {answer}")


class REPLEnvironment:
    """
    A persistent Python REPL environment for RLM execution.

    Features:
    - Persistent namespace across executions
    - Injected `context` variable
    - Injected `llm_query` function for recursive LLM calls
    - FINAL() and FINAL_VAR() termination functions
    - Captured stdout/stderr
    - Configurable output truncation
    """

    def __init__(
        self,
        context: str,
        llm_query_fn: Callable[[str], str],
        max_output_chars: int = 10000,
    ):
        """
        Initialize the REPL environment.

        Args:
            context: The input context to be analyzed
            llm_query_fn: Function to call for recursive LLM queries
            max_output_chars: Maximum characters to return from execution output
        """
        self.context = context
        self.llm_query_fn = llm_query_fn
        self.max_output_chars = max_output_chars
        self.terminated = False
        self.final_answer: Optional[str] = None

        # Initialize namespace with injected functions
        self._namespace: dict[str, Any] = {}
        self._setup_namespace()

    def _setup_namespace(self) -> None:
        """Set up the execution namespace with injected functions and context."""

        def final(answer: Any) -> None:
            """Terminate execution and return the final answer."""
            self.terminated = True
            self.final_answer = str(answer)
            raise TerminationSignal(str(answer), is_var=False)

        def final_var(var_name: str) -> None:
            """Terminate execution and return the value of a variable."""
            if var_name not in self._namespace:
                raise NameError(f"Variable '{var_name}' not found in namespace")
            self.terminated = True
            self.final_answer = str(self._namespace[var_name])
            raise TerminationSignal(var_name, is_var=True)

        def llm_query(prompt: str) -> str:
            """Query a sub-LLM with the given prompt."""
            return self.llm_query_fn(prompt)

        # Inject into namespace
        self._namespace = {
            'context': self.context,
            'llm_query': llm_query,
            'FINAL': final,
            'FINAL_VAR': final_var,
            # Common imports for convenience
            '__builtins__': __builtins__,
        }

        # Pre-import common modules
        exec("import re", self._namespace)
        exec("import json", self._namespace)
        exec("from collections import Counter, defaultdict", self._namespace)

    def execute(self, code: str) -> tuple[str, bool, Optional[str]]:
        """
        Execute Python code in the REPL environment.

        Args:
            code: Python code to execute

        Returns:
            Tuple of (output, terminated, final_answer)
            - output: Combined stdout/stderr from execution
            - terminated: Whether FINAL/FINAL_VAR was called
            - final_answer: The final answer if terminated
        """
        # Capture stdout and stderr
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        captured_output = io.StringIO()

        try:
            sys.stdout = captured_output
            sys.stderr = captured_output

            # Execute the code
            exec(code, self._namespace)

        except TerminationSignal as e:
            # FINAL() or FINAL_VAR() was called
            output = captured_output.getvalue()
            if e.is_var:
                # Resolve the variable
                self.final_answer = str(self._namespace.get(e.answer, e.answer))
            return self._truncate_output(output), True, self.final_answer

        except Exception as e:
            # Execution error - capture traceback
            error_msg = traceback.format_exc()
            captured_output.write(f"\n[Error]\n{error_msg}")

        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr

        output = captured_output.getvalue()
        return self._truncate_output(output), self.terminated, self.final_answer

    def _truncate_output(self, output: str) -> str:
        """Truncate output if it exceeds max length."""
        if len(output) > self.max_output_chars:
            half = self.max_output_chars // 2
            return (
                output[:half] +
                f"\n\n... [truncated {len(output) - self.max_output_chars} chars] ...\n\n" +
                output[-half:]
            )
        return output

    def get_variable(self, name: str) -> Any:
        """Get a variable from the namespace."""
        return self._namespace.get(name)

    def set_variable(self, name: str, value: Any) -> None:
        """Set a variable in the namespace."""
        self._namespace[name] = value

    def get_namespace_summary(self) -> dict[str, str]:
        """Get a summary of user-defined variables in the namespace."""
        excluded = {'context', 'llm_query', 'FINAL', 'FINAL_VAR', '__builtins__',
                   're', 'json', 'Counter', 'defaultdict'}
        summary = {}
        for name, value in self._namespace.items():
            if name not in excluded and not name.startswith('_'):
                val_str = str(value)
                if len(val_str) > 100:
                    val_str = val_str[:100] + "..."
                summary[name] = f"{type(value).__name__}: {val_str}"
        return summary
