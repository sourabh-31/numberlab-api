from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "NumberLab API"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_primes():
    response = client.get("/api/v1/primes?start=1&end=10")

    assert response.status_code == 200
    assert response.json()["primes"] == [2, 3, 5, 7]


def test_invalid_prime_range():
    response = client.get("/api/v1/primes?start=100&end=10")
    assert response.status_code == 400


def test_prime():
    assert client.get("/api/v1/prime/17").json()["is_prime"] is True
    assert client.get("/api/v1/prime/18").json()["is_prime"] is False


def test_factors():
    response = client.get("/api/v1/factors/12")

    assert response.status_code == 200
    assert response.json()["factors"] == [1, 2, 3, 4, 6, 12]


def test_invalid_factors():
    response = client.get("/api/v1/factors/0")
    assert response.status_code == 400


def test_gcd():
    response = client.get("/api/v1/gcd?a=48&b=18")
    assert response.json()["gcd"] == 6


def test_lcm():
    response = client.get("/api/v1/lcm?a=12&b=18")
    assert response.json()["lcm"] == 36


def test_fibonacci():
    response = client.get("/api/v1/fibonacci?count=7")

    assert response.json()["sequence"] == [
        0, 1, 1, 2, 3, 5, 8
    ]


def test_collatz():
    response = client.get("/api/v1/collatz/6")

    assert response.status_code == 200
    assert response.json()["sequence"] == [6, 3, 10, 5, 16, 8, 4, 2, 1]
    assert response.json()["steps"] == 8


def test_metrics():
    response = client.get("/metrics")

    assert response.status_code == 200
    assert "numberlab_http_requests_total" in response.text


def test_missing_parameters():
    response = client.get("/api/v1/gcd?a=48")
    assert response.status_code == 422


def test_invalid_fibonacci_count():
    response = client.get("/api/v1/fibonacci?count=1001")
    assert response.status_code == 422