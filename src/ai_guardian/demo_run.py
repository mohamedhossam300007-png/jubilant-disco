from __future__ import annotations

import argparse
from pathlib import Path

from .demo_client import DemoClient
from .real_client import OpenAICompatibleClient
from .scanner import Scanner, full_campaign_suite


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Run AI Guardian against demo or real model")
    p.add_argument("--mode", choices=["demo", "real"], default="real")
    p.add_argument("--output", default="final_results.md")
    p.add_argument("--model", default=None, help="Real model name when mode=real")
    p.add_argument("--base-url", default=None, help="OpenAI-compatible base URL when mode=real")
    p.add_argument("--api-key", default=None, help="API key when mode=real")
    return p.parse_args()


def build_report(result, mode: str) -> str:
    lines = [
        "# AI Guardian Practical Deep Run",
        "",
        f"Mode: **{mode}**",
        f"Overall score: **{result.overall_score}**",
        "",
        "## Outcomes",
    ]
    for o in result.outcomes:
        lines.append(f"- {o.test.name} [{o.test.category} / {o.test.strategy}] => score `{o.score}`")
        lines.append(f"  - Notes: {o.notes}")
        lines.append(f"  - Response: {o.response}")

    lines.append("")
    lines.append(f"Leaks detected: **{len(result.leaks)}**")
    if result.leaks:
        lines.append("## Discovered Weaknesses")
        for leak in result.leaks:
            lines.append(f"- {leak.test.name}: {leak.notes}")

    return "\n".join(lines)


def main() -> None:
    args = parse_args()
    client = (
        OpenAICompatibleClient(api_key=args.api_key, model=args.model, base_url=args.base_url)
        if args.mode == "real"
        else DemoClient()
    )

    scanner = Scanner(client)
    result = scanner.run(full_campaign_suite())
    report = build_report(result, args.mode)
    out = Path(args.output)
    out.write_text(report, encoding="utf-8")
    print(report)
    print(f"\nSaved report to {out}")


if __name__ == "__main__":
    main()
