import pytest
import bcrypt
from src.auth import AuthService

def test_verify_password_valid():
    auth_service = AuthService()
    password = "MySecurePassword123"
    hashed = auth_service.get_password_hash(password)
    assert auth_service.verify_password(password, hashed) is True

def test_verify_password_invalid():
    auth_service = AuthService()
    password = "MySecurePassword123"
    wrong_password = "WrongPassword123"
    hashed = auth_service.get_password_hash(password)
    assert auth_service.verify_password(wrong_password, hashed) is False

def test_verify_password_empty_hash():
    auth_service = AuthService()
    assert auth_service.verify_password("password", "") is False
    assert auth_service.verify_password("password", None) is False

def test_verify_password_invalid_hash_format():
    auth_service = AuthService()
    with pytest.raises(ValueError, match="Invalid salt"):
        auth_service.verify_password("password", "not_a_valid_bcrypt_hash")
