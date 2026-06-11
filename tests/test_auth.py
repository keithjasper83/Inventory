import pytest
from src.auth import AuthService

def test_get_password_hash():
    auth_service = AuthService()
    password = "my_secure_password"
    hashed = auth_service.get_password_hash(password)

    assert isinstance(hashed, str)
    assert hashed != password
    assert hashed.startswith("$2b$")

def test_verify_password_correct():
    auth_service = AuthService()
    password = "my_secure_password"
    hashed = auth_service.get_password_hash(password)

    assert auth_service.verify_password(password, hashed) is True

def test_verify_password_incorrect():
    auth_service = AuthService()
    password = "my_secure_password"
    hashed = auth_service.get_password_hash(password)

    assert auth_service.verify_password("wrong_password", hashed) is False

def test_verify_password_empty_hash():
    auth_service = AuthService()
    assert auth_service.verify_password("password", "") is False
    assert auth_service.verify_password("password", None) is False

def test_verify_password_invalid_hash_format():
    auth_service = AuthService()
    with pytest.raises(ValueError):
        auth_service.verify_password("password", "invalid_hash_format")
