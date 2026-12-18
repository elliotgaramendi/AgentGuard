import unittest

from fastapi.testclient import TestClient

from src.api.main import app


class FakeModel:
  def predict(self, texts):
    return ["IN_SCOPE"]


class ApiTest(unittest.TestCase):
  def test_contract(self):
    # A fake model checks the API independently from model quality.
    with TestClient(app) as client:
      app.state.model = FakeModel()
      self.assertEqual(client.post("/classify", json={"text": "balance"}).json()["label"], "IN_SCOPE")
      self.assertEqual(client.post("/classify", json={"text": "   "}).status_code, 422)
      app.state.model = None
      self.assertEqual(client.post("/classify", json={"text": "balance"}).status_code, 503)


if __name__ == "__main__":
  unittest.main()
