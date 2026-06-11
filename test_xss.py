from fastapi.testclient import TestClient
from src.main import app
from fastapi import HTTPException

@app.get("/test-error")
async def test_error():
    raise HTTPException(status_code=400, detail="<script>alert(1)</script>")

client = TestClient(app)
response = client.get("/test-error")
print(response.text)
