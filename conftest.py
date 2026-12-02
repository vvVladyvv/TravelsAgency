import os
os.environ["DATABASE_URL"] = "sqlite:///app.db"
from app.database import Base, engine
import pytest

print("URL del engine:", engine.url)

@pytest.fixture(autouse=True)
def clear():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield

