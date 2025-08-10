"""Command-line interface for OpenStatistics."""

from __future__ import annotations

import argparse
import json
import sys
from typing import List

from ..core import evaluation as eval_core
from ..core import statistics as stats
from ..integrations import llm as llm_integration


def _parse_floats(text: str) -> List[float]:
    return [float(v) for v in text.split(",") if v.strip()]


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="openstats", description="OpenStatistics CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_mean = sub.add_parser("mean", help="Compute mean of comma-separated numbers")
    p_mean.add_argument("values", help="Comma-separated numbers, e.g., 1,2,3")

    p_t = sub.add_parser("ttest", help="Two-sample Welch t-test for lists a,b")
    p_t.add_argument("a", help="Comma-separated numbers for sample A")
    p_t.add_argument("b", help="Comma-separated numbers for sample B")

    p_acc = sub.add_parser("accuracy", help="Compute classification accuracy")
    p_acc.add_argument("y_true", help="Comma-separated 0/1 labels")
    p_acc.add_argument("y_pred", help="Comma-separated 0/1 predictions")

    p_llm = sub.add_parser("llm", help="Call `llm` integration to complete a prompt")
    p_llm.add_argument("prompt", help="Prompt text")
    p_llm.add_argument("--model", default=None)

    args = parser.parse_args(argv)

    if args.cmd == "mean":
        values = _parse_floats(args.values)
        result = {"mean": stats.mean(values)}
        print(json.dumps(result))
        return 0
    if args.cmd == "ttest":
        a = _parse_floats(args.a)
        b = _parse_floats(args.b)
        t, dof = stats.two_sample_ttest(a, b, equal_var=False)
        print(json.dumps({"t": t, "df": dof}))
        return 0
    if args.cmd == "accuracy":
        y_true = [int(v) for v in args.y_true.split(",") if v.strip()]
        y_pred = [int(v) for v in args.y_pred.split(",") if v.strip()]
        print(json.dumps({"accuracy": eval_core.accuracy(y_true, y_pred)}))
        return 0
    if args.cmd == "llm":
        try:
            text = llm_integration.llm_complete(args.prompt, model=args.model)
        except Exception as exc:
            print(json.dumps({"error": str(exc)}))
            return 1
        print(json.dumps({"text": text}))
        return 0

    return 1  # pragma: no cover


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
