from fastapi.testclient import TestClient
from main import app
from pathlib import Path

#Load my api object
client = TestClient(app)
#Stored my folder images route and read bytes of the file
FIXTURES = Path(__file__).parent / "images"
image_bit = Path(FIXTURES / "user.png").read_bytes()
#Prepare user data for the test
data = {"username": "Tesst", "age": 20, "email": "test@gmail.com", "password": "3980lkj3980lkj"}

def test_user_registration():
    response = client.post("/user/register", data=data,
    files={"image":("user.png", image_bit, "image/png")})
    assert response.status_code == 201

def test_user_duplication():
    call1 = client.post("/user/register", data=data,
    files={"image":("user.png", image_bit, "image/png")})
    assert call1.status_code == 201    

    call2 = client.post("/user/register", data=data,
    files={"image":("user.png", image_bit, "image/png")})
    assert call2.status_code == 409


