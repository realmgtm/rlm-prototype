#!/usr/bin/env python3
"""
RLM Demo - Mining Incident Analysis

This script demonstrates the Recursive Language Model (RLM) prototype
analyzing a coal mining operations report to answer complex queries.

Usage:
    # With Anthropic API
    export ANTHROPIC_API_KEY=your_key
    python examples/demo.py

    # With OpenAI API
    export OPENAI_API_KEY=your_key
    python examples/demo.py --provider openai

    # Specify model
    python examples/demo.py --model claude-sonnet-4-20250514

    # Custom query
    python examples/demo.py --query "What caused the unplanned stoppages?"
"""

import argparse
import os
import sys

# Add parent directory to path for local imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rlm import RLM, RLMConfig, create_anthropic_llm_fn, create_openai_llm_fn
from mining_context import MINING_INCIDENT_REPORT, SAMPLE_QUERIES


def run_demo(
    provider: str = "anthropic",
    model: str | None = None,
    query: str | None = None,
    verbose: bool = True,
    max_iterations: int = 15,
):
    """Run the RLM demo with the mining incident report."""

    # Select query
    if query is None:
        query = SAMPLE_QUERIES[0]  # Default: patterns before unplanned stoppages

    print("=" * 80)
    print("RLM PROTOTYPE DEMO - Mining Incident Analysis")
    print("=" * 80)
    print(f"\nProvider: {provider}")
    print(f"Context size: {len(MINING_INCIDENT_REPORT):,} characters")
    print(f"Query: {query}")
    print("=" * 80)

    # Create LLM function based on provider
    if provider == "anthropic":
        model = model or "claude-sonnet-4-20250514"
        print(f"Model: {model}")

        if not os.getenv("ANTHROPIC_API_KEY"):
            print("\nError: ANTHROPIC_API_KEY environment variable not set")
            print("Please set it with: export ANTHROPIC_API_KEY=your_key")
            sys.exit(1)

        llm_fn = create_anthropic_llm_fn(model=model)

    elif provider == "openai":
        model = model or "gpt-4o"
        print(f"Model: {model}")

        if not os.getenv("OPENAI_API_KEY"):
            print("\nError: OPENAI_API_KEY environment variable not set")
            print("Please set it with: export OPENAI_API_KEY=your_key")
            sys.exit(1)

        llm_fn = create_openai_llm_fn(model=model)

    else:
        print(f"\nError: Unknown provider '{provider}'")
        print("Supported providers: anthropic, openai")
        sys.exit(1)

    # Configure RLM
    config = RLMConfig(
        max_iterations=max_iterations,
        max_output_chars=8000,
        verbose=verbose,
    )

    # Create RLM instance
    rlm = RLM(llm_fn=llm_fn, config=config)

    print("\n" + "-" * 80)
    print("Starting RLM execution...")
    print("-" * 80 + "\n")

    # Run completion
    result = rlm.completion(context=MINING_INCIDENT_REPORT, query=query)

    # Display results
    print("\n" + "=" * 80)
    print("RESULTS")
    print("=" * 80)

    if result.success:
        print(f"\nStatus: SUCCESS")
        print(f"Iterations: {result.iterations}")
        print(f"\nAnswer:")
        print("-" * 40)
        print(result.answer)
        print("-" * 40)
    else:
        print(f"\nStatus: FAILED")
        print(f"Iterations: {result.iterations}")
        print(f"Error: {result.error}")

    # Summary of execution steps
    print(f"\n\nExecution Summary:")
    print("-" * 40)
    for i, step in enumerate(result.steps, 1):
        code_count = len(step.code_blocks)
        output_len = len(step.execution_output)
        status = "TERMINATED" if step.terminated else "continued"
        print(f"Step {i}: {code_count} code blocks, {output_len} chars output [{status}]")

    return result


def main():
    parser = argparse.ArgumentParser(
        description="RLM Demo - Mining Incident Analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Sample queries:
  1. "What were the common patterns in the 48-72 hours before the unplanned shearer stoppages at Site A?"
  2. "Have any sites seen intermittent current spikes on ranging arms in thin seam sections? What fixed it?"
  3. "Flag any shifts where hydraulic pressures exceeded OEM limits or violated maintenance intervals."
        """,
    )

    parser.add_argument(
        "--provider",
        choices=["anthropic", "openai"],
        default="anthropic",
        help="LLM provider to use (default: anthropic)",
    )

    parser.add_argument(
        "--model",
        type=str,
        help="Model name to use (default: claude-sonnet-4-20250514 for Anthropic, gpt-4o for OpenAI)",
    )

    parser.add_argument(
        "--query",
        type=str,
        help="Query to analyze (default: patterns before unplanned stoppages)",
    )

    parser.add_argument(
        "--query-index",
        type=int,
        choices=[0, 1, 2, 3, 4],
        help="Use one of the sample queries by index (0-4)",
    )

    parser.add_argument(
        "--max-iterations",
        type=int,
        default=15,
        help="Maximum number of iterations (default: 15)",
    )

    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Reduce output verbosity",
    )

    parser.add_argument(
        "--list-queries",
        action="store_true",
        help="List sample queries and exit",
    )

    args = parser.parse_args()

    if args.list_queries:
        print("Sample queries:")
        for i, q in enumerate(SAMPLE_QUERIES):
            print(f"  {i}: {q}")
        sys.exit(0)

    query = args.query
    if args.query_index is not None:
        query = SAMPLE_QUERIES[args.query_index]

    run_demo(
        provider=args.provider,
        model=args.model,
        query=query,
        verbose=not args.quiet,
        max_iterations=args.max_iterations,
    )


if __name__ == "__main__":
    main()
