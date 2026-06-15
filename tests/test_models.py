from src.models import User

def test_user_has_role_user():
    user = User(role='user')
    assert user.has_role('user') is True
    assert user.has_role('reviewer') is False
    assert user.has_role('admin') is False
    assert user.has_role('unknown') is True

def test_user_has_role_reviewer():
    reviewer = User(role='reviewer')
    assert reviewer.has_role('user') is True
    assert reviewer.has_role('reviewer') is True
    assert reviewer.has_role('admin') is False
    assert reviewer.has_role('unknown') is True

def test_user_has_role_admin():
    admin = User(role='admin')
    assert admin.has_role('user') is True
    assert admin.has_role('reviewer') is True
    assert admin.has_role('admin') is True
    assert admin.has_role('unknown') is True

def test_user_has_role_unknown():
    unknown = User(role='unknown')
    assert unknown.has_role('user') is False
    assert unknown.has_role('reviewer') is False
    assert unknown.has_role('admin') is False
    assert unknown.has_role('unknown') is True
