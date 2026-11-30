from fastapi.testclient import TestClient
from main import app
from pathlib import Path

client = TestClient(app)
FIXTURES = Path(__file__).parent / "images"



def test_user_registration():
    image_bit = Path(FIXTURES / "user.png").read_bytes()
    response = client.post("/user/register", data={
        "username": "yensi12", "age": 23, "email": "Yensi23@gmail.com", "password": "3980lkj3980lkj"
    },
    files={"image":("user.png", image_bit, "image/png")})

    assert response.status_code == 201