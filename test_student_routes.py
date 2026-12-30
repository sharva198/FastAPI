from __future__ import annotations

from fastapi import FastAPI
from fastapi.testclient import TestClient

from student_routes import router as student_router

app = FastAPI()
app.include_router(student_router)
client = TestClient(app)


def test_student_crud_and_validation() -> None:
    payload = {
        "roll_no": 2601202,
        "name": "Sharva Warghade",
        "course": "MCA",
        "fees_paid": 25000.0,
    }
    created = client.post("/students", json=payload)
    assert created.status_code == 201
    student_id = created.json()["id"]

    dup = client.post("/students", json=payload)
    assert dup.status_code == 409

    filtered = client.get("/students", params={"course": "MCA"})
    assert filtered.status_code == 200
    assert any(item["id"] == student_id for item in filtered.json())

    missing = client.get("/students/999999")
    assert missing.status_code == 404


if __name__ == "__main__":
    test_student_crud_and_validation()
    print("Student route checks passed.")
