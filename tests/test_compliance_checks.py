import pytest
from src.compliance.checks import (
    ClockComplianceCheck,
    DataIntegrityCheck,
    SecurityComplianceCheck,
    run_compliance_checks,
    validate_clock_data
)

def test_clock_compliance_check_valid_data():
    """Test clock compliance check with valid data"""
    check = ClockComplianceCheck()
    valid_data = {
        "clock_id": "test-clock-123",
        "timestamp": "2023-01-01T12:00:00Z",
        "content": {
            "title": "Test Clock",
            "description": "A test clock entry",
            "domain": "test-domain"
        }
    }

    result = check.validate(valid_data)
    assert result["passed"] == True
    assert len(result["errors"]) == 0

def test_clock_compliance_check_missing_fields():
    """Test clock compliance check with missing required fields"""
    check = ClockComplianceCheck()
    invalid_data = {
        "clock_id": "test-clock-123",
        "timestamp": "2023-01-01T12:00:00Z"
        # Missing content field
    }

    result = check.validate(invalid_data)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_clock_compliance_check_invalid_timestamp():
    """Test clock compliance check with invalid timestamp"""
    check = ClockComplianceCheck()
    invalid_data = {
        "clock_id": "test-clock-123",
        "timestamp": "invalid-timestamp",
        "content": {
            "title": "Test Clock",
            "description": "A test clock entry",
            "domain": "test-domain"
        }
    }

    result = check.validate(invalid_data)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_data_integrity_check_valid_data():
    """Test data integrity check with valid data"""
    check = DataIntegrityCheck()
    valid_data = {
        "field1": "value1",
        "field2": "value2"
    }

    result = check.validate(valid_data)
    assert result["passed"] == True
    assert len(result["errors"]) == 0

def test_data_integrity_check_null_values():
    """Test data integrity check with null values"""
    check = DataIntegrityCheck()
    invalid_data = {
        "field1": "value1",
        "field2": None
    }

    result = check.validate(invalid_data)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_security_compliance_check_no_sensitive_data():
    """Test security compliance check with no sensitive data"""
    check = SecurityComplianceCheck()
    valid_data = {
        "field1": "value1",
        "field2": "value2"
    }

    result = check.validate(valid_data)
    assert result["passed"] == True
    assert len(result["errors"]) == 0

def test_security_compliance_check_sensitive_data():
    """Test security compliance check with sensitive data"""
    check = SecurityComplianceCheck()
    invalid_data = {
        "field1": "value1",
        "password": "secret123"
    }

    result = check.validate(invalid_data)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_run_compliance_checks():
    """Test running all compliance checks"""
    valid_data = {
        "clock_id": "test-clock-123",
        "timestamp": "2023-01-01T12:00:00Z",
        "content": {
            "title": "Test Clock",
            "description": "A test clock entry",
            "domain": "test-domain"
        }
    }

    result = run_compliance_checks(valid_data)
    assert result["passed"] == True
    assert result["summary"]["total_checks"] == 3

def test_validate_clock_data_convenience_function():
    """Test the convenience function for validating clock data"""
    valid_data = {
        "clock_id": "test-clock-123",
        "timestamp": "2023-01-01T12:00:00Z",
        "content": {
            "title": "Test Clock",
            "description": "A test clock entry",
            "domain": "test-domain"
        }
    }

    result = validate_clock_data(valid_data)
    assert result["passed"] == True
    assert result["summary"]["total_checks"] == 3

def test_clock_compliance_check_empty_data():
    """Test clock compliance check with empty data"""
    check = ClockComplianceCheck()
    invalid_data = {}

    result = check.validate(invalid_data)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_clock_compliance_check_invalid_content_type():
    """Test clock compliance check with invalid content type"""
    check = ClockComplianceCheck()
    invalid_data = {
        "clock_id": "test-clock-123",
        "timestamp": "2023-01-01T12:00:00Z",
        "content": "not-a-dict"  # Should be a dict
    }

    result = check.validate(invalid_data)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_clock_compliance_check_missing_content_fields():
    """Test clock compliance check with missing content fields"""
    check = ClockComplianceCheck()
    invalid_data = {
        "clock_id": "test-clock-123",
        "timestamp": "2023-01-01T12:00:00Z",
        "content": {
            "title": "Test Clock"
            # Missing description and domain
        }
    }

    result = check.validate(invalid_data)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_data_integrity_check_empty_string_values():
    """Test data integrity check with empty string values"""
    check = DataIntegrityCheck()
    invalid_data = {
        "field1": "value1",
        "field2": ""  # Empty string
    }

    result = check.validate(invalid_data)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_data_integrity_check_whitespace_only_strings():
    """Test data integrity check with whitespace-only strings"""
    check = DataIntegrityCheck()
    invalid_data = {
        "field1": "value1",
        "field2": "   "  # Whitespace only
    }

    result = check.validate(invalid_data)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_security_compliance_check_multiple_sensitive_fields():
    """Test security compliance check with multiple sensitive fields"""
    check = SecurityComplianceCheck()
    invalid_data = {
        "field1": "value1",
        "password": "secret123",
        "api_key": "abc123"
    }

    result = check.validate(invalid_data)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_run_compliance_checks_with_empty_data():
    """Test running all compliance checks with empty data"""
    invalid_data = {}

    result = run_compliance_checks(invalid_data)
    assert result["passed"] == False
    assert result["summary"]["total_checks"] == 3

def test_clock_compliance_check_none_data():
    """Test clock compliance check with None data"""
    check = ClockComplianceCheck()

    result = check.validate(None)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_data_integrity_check_none_data():
    """Test data integrity check with None data"""
    check = DataIntegrityCheck()

    result = check.validate(None)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

def test_security_compliance_check_none_data():
    """Test security compliance check with None data"""
    check = SecurityComplianceCheck()

    result = check.validate(None)
    assert result["passed"] == False
    assert len(result["errors"]) > 0

if __name__ == "__main__":
    pytest.main([__file__])