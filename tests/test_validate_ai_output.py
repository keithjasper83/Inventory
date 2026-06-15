import pytest
from src.tasks import validate_ai_output

def test_validate_ai_output_none():
    assert validate_ai_output(None, "test_field") is False

def test_validate_ai_output_empty_string():
    assert validate_ai_output("", "test_field") is False
    assert validate_ai_output("   ", "test_field") is False

def test_validate_ai_output_empty_list_dict():
    assert validate_ai_output([], "test_field") is False
    assert validate_ai_output({}, "test_field") is False

def test_validate_ai_output_valid_values():
    assert validate_ai_output("valid string", "test_field") is True
    assert validate_ai_output(["item"], "test_field") is True
    assert validate_ai_output({"key": "value"}, "test_field") is True
    assert validate_ai_output(123, "test_field") is True

def test_validate_ai_output_expected_type():
    assert validate_ai_output("string", "test_field", expected_type=str) is True
    assert validate_ai_output(123, "test_field", expected_type=int) is True
    assert validate_ai_output(["item"], "test_field", expected_type=list) is True
    assert validate_ai_output({"key": "value"}, "test_field", expected_type=dict) is True

def test_validate_ai_output_wrong_expected_type():
    assert validate_ai_output("123", "test_field", expected_type=int) is False
    assert validate_ai_output(123, "test_field", expected_type=str) is False
    assert validate_ai_output(["item"], "test_field", expected_type=dict) is False
