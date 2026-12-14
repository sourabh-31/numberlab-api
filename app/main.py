from time import perf_counter
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

from app import algorithms
from app.metrics import REQUEST_COUNT, REQUEST_LATENCY

app = FastAPI(
    title="NumberLab API",
    description="A mathematical REST API built to demonstrate DevOps and SRE practices.",
    version="1.0.0",
)


@app.middleware("http")
async def prometheus_middleware(request: Request, call_next):
    if request.url.path == "/metrics":
        return await call_next(request)

    start_time = perf_counter()

    try:
        response = await call_next(request)
        return response
    except Exception:
        raise
    finally:
        duration = perf_counter() - start_time

        route = request.scope.get("route")
        endpoint = getattr(route, "path", request.url.path)

        status = str(
            getattr(locals().get("response"), "status_code", 500)
        )

        REQUEST_COUNT.labels(
            request.method, endpoint, status
        ).inc()

        REQUEST_LATENCY.labels(
            request.method, endpoint
        ).observe(duration)


@app.get("/")
async def root():
    return {
        "name": "NumberLab API",
        "version": "1.0.0",
        "description": "Mathematical REST API",
        "docs": "/docs",
        "health": "/health",
        "metrics": "/metrics",
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/api/v1/primes")
async def primes(
    start: Annotated[int, Query(ge=1, le=10_000_000)] = 1,
    end: Annotated[int, Query(ge=1, le=10_000_000)] = 100,
):
    if end < start:
        raise HTTPException(
            status_code=400,
            detail="End must be greater than or equal to start.",
        )

    if end - start > 100_000:
        raise HTTPException(
            status_code=400,
            detail="Maximum range width is 100,000.",
        )

    result = algorithms.get_primes(start, end)

    return {
        "start": start,
        "end": end,
        "count": len(result),
        "primes": result,
    }


@app.get("/api/v1/prime/{number}")
async def prime(number: int):
    if number > 10**12 or number < -10**12:
        raise HTTPException(
            status_code=400,
            detail="Number must be between -10^12 and 10^12.",
        )

    return {
        "number": number,
        "is_prime": algorithms.is_prime(number),
    }


@app.get("/api/v1/factors/{number}")
async def factors(number: int):
    if number < 1 or number > 10**10:
        raise HTTPException(
            status_code=400,
            detail="Number must be between 1 and 10^10.",
        )

    result = algorithms.get_factors(number)

    return {
        "number": number,
        "count": len(result),
        "factors": result,
    }


@app.get("/api/v1/gcd")
async def gcd(
    a: Annotated[int, Query(ge=-(10**18), le=10**18)],
    b: Annotated[int, Query(ge=-(10**18), le=10**18)],
):
    return {
        "a": a,
        "b": b,
        "gcd": algorithms.calculate_gcd(a, b),
    }


@app.get("/api/v1/lcm")
async def lcm(
    a: Annotated[int, Query(ge=-(10**18), le=10**18)],
    b: Annotated[int, Query(ge=-(10**18), le=10**18)],
):
    return {
        "a": a,
        "b": b,
        "lcm": algorithms.calculate_lcm(a, b),
    }


@app.get("/api/v1/fibonacci")
async def fibonacci(
    count: Annotated[int, Query(ge=0, le=1000)] = 10,
):
    result = algorithms.generate_fibonacci(count)

    return {
        "count": count,
        "sequence": result,
    }


@app.get("/api/v1/collatz/{number}")
async def collatz(number: int):
    if number < 1 or number > 10_000_000:
        raise HTTPException(
            status_code=400,
            detail="Number must be between 1 and 10,000,000.",
        )

    result = algorithms.generate_collatz(number)

    if len(result) > 100_000:
        raise HTTPException(
            status_code=400,
            detail="Collatz sequence exceeds the maximum allowed length.",
        )

    return {
        "starting_number": number,
        "steps": len(result) - 1,
        "sequence": result,
    }


@app.get("/metrics")
async def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST,
    )