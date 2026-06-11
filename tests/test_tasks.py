import pytest
from src.tasks import validate_ai_output

def test_validate_ai_output_null():
    assert validate_ai_output(None, "field_name") is False

def test_validate_ai_output_empty_string():
    assert validate_ai_output("   ", "field_name") is False
    assert validate_ai_output("", "field_name") is False

def test_validate_ai_output_empty_collections():
    assert validate_ai_output([], "field_name") is False
    assert validate_ai_output({}, "field_name") is False

def test_validate_ai_output_type_validation():
    assert validate_ai_output(123, "field_name", int) is True
    assert validate_ai_output("test", "field_name", int) is False
    assert validate_ai_output([1, 2], "field_name", list) is True
    assert validate_ai_output({"a": 1}, "field_name", dict) is True

def test_validate_ai_output_valid_no_type():
    assert validate_ai_output("valid string", "field_name") is True
    assert validate_ai_output(123, "field_name") is True

