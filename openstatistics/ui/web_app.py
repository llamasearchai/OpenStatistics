"""Minimal FastAPI app exposing a few endpoints for statistics."""

from __future__ import annotations

from typing import List

try:  # Optional dependency
    from fastapi import FastAPI, HTTPException, Query
except Exception as exc:  # pragma: no cover - optional
    FastAPI = None  # type: ignore
    HTTPException = Exception  # type: ignore
    Query = None  # type: ignore

from ..core.statistics import mean, two_sample_ttest


def create_app() -> "FastAPI":  # type: ignore[name-defined]
    if FastAPI is None:  # pragma: no cover - optional
        raise RuntimeError("FastAPI not installed. Use `pip install openstatistics[api]`.")
    app = FastAPI(title="OpenStatistics API")

    @app.get("/mean")
    def get_mean(values: List[float] = Query(..., description="List of numbers")) -> dict:
        return {"mean": mean(values)}

    @app.get("/ttest")
    def get_ttest(a: List[float] = Query(...), b: List[float] = Query(...)) -> dict:
        try:
            t, df = two_sample_ttest(a, b, equal_var=False)
        except Exception as exc:  # pragma: no cover - simple mapping
            raise HTTPException(status_code=400, detail=str(exc))
        return {"t": t, "df": df}

    return app


app = None
try:  # pragma: no cover - runtime convenience
    app = create_app()
except Exception:
    # API not available unless optional deps present
    app = None
