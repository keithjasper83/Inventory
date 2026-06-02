from fastapi.testclient import TestClient
from src.main import app
from fastapi import APIRouter, HTTPException

# Add a test endpoint
router = APIRouter()


@router.get("/vuln")
def vuln_endpoint(q: str):
    raise HTTPException(status_code=400, detail=f"Invalid query: {q}")


app.include_router(router)

client = TestClient(app)


def test_xss():
    response = client.get("/vuln?q=<script>alert(1)</script>")
    print("Response status:", response.status_code)
    print("Response content:", response.text)
    assert "<script>" not in response.text
    assert "&lt;script&gt;" in response.text
    print("Test passed!")


if __name__ == "__main__":
    test_xss()
