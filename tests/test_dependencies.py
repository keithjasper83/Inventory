import pytest
from unittest.mock import MagicMock
from fastapi import Request, HTTPException
from sqlalchemy.orm import Session
from src.dependencies import get_current_user, require_user, require_role, require_admin, require_reviewer
from src.models import User

def test_get_current_user_no_user_id():
    request = MagicMock(spec=Request)
    request.session.get.return_value = None
    db = MagicMock(spec=Session)

    result = get_current_user(request=request, db=db)

    assert result is None
    db.query.assert_not_called()

def test_get_current_user_with_user_id():
    request = MagicMock(spec=Request)
    request.session.get.return_value = 1
    db = MagicMock(spec=Session)
    user_mock = MagicMock(spec=User)

    query_mock = db.query.return_value
    filter_mock = query_mock.filter.return_value
    filter_mock.first.return_value = user_mock

    result = get_current_user(request=request, db=db)

    assert result == user_mock
    db.query.assert_called_once_with(User)

def test_require_user_success():
    user_mock = MagicMock(spec=User)
    result = require_user(user=user_mock)
    assert result == user_mock

def test_require_user_fails():
    with pytest.raises(HTTPException) as excinfo:
        require_user(user=None)
    assert excinfo.value.status_code == 401
    assert excinfo.value.detail == "Not authenticated"

def test_require_role_success():
    user_mock = MagicMock(spec=User)
    user_mock.has_role.return_value = True

    role_checker = require_role("admin")
    result = role_checker(user=user_mock)

    assert result == user_mock
    user_mock.has_role.assert_called_once_with("admin")

def test_require_role_fails():
    user_mock = MagicMock(spec=User)
    user_mock.has_role.return_value = False

    role_checker = require_role("admin")
    with pytest.raises(HTTPException) as excinfo:
        role_checker(user=user_mock)

    assert excinfo.value.status_code == 403
    assert excinfo.value.detail == "Insufficient privileges. Required role: admin"
    user_mock.has_role.assert_called_once_with("admin")

def test_require_admin_success():
    user_mock = MagicMock(spec=User)
    user_mock.has_role.return_value = True

    result = require_admin(user=user_mock)

    assert result == user_mock
    user_mock.has_role.assert_called_once_with("admin")

def test_require_admin_fails():
    user_mock = MagicMock(spec=User)
    user_mock.has_role.return_value = False

    with pytest.raises(HTTPException) as excinfo:
        require_admin(user=user_mock)

    assert excinfo.value.status_code == 403
    assert excinfo.value.detail == "Admin privileges required"

def test_require_reviewer_success():
    user_mock = MagicMock(spec=User)
    user_mock.has_role.return_value = True

    result = require_reviewer(user=user_mock)

    assert result == user_mock
    user_mock.has_role.assert_called_once_with("reviewer")

def test_require_reviewer_fails():
    user_mock = MagicMock(spec=User)
    user_mock.has_role.return_value = False

    with pytest.raises(HTTPException) as excinfo:
        require_reviewer(user=user_mock)

    assert excinfo.value.status_code == 403
    assert excinfo.value.detail == "Reviewer privileges required"
