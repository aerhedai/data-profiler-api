from fastapi.testclient import TestClient
from app.main import app
import os
import pandas as pd

client = TestClient(app)

def test_profile_csv(tmp_path, monkeypatch):
    # prepare file
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    df = pd.DataFrame({"a":[1,2,None], "b":["x","y","z"]})
    path = tmp_path / "123.csv"
    df.to_csv(path, index=False)
    # call
    response = client.get("/profile", params={"dataset_id": "123"})
    assert response.status_code == 200
    data = response.json()
    assert data["n_rows"] == 3 and data["n_columns"] == 2
    assert "a" in data["columns"] and data["columns"]["a"]["missing_count"] == 1

def test_not_found(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    response = client.get("/profile", params={"dataset_id": "doesnotexist"})
    assert response.status_code == 404
