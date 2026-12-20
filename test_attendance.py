import pytest
from attendance import clean_status, attendance_percent, is_valid_email

def test_clean_status_valid():
    assert clean_status("Present") == "Present"

def test_clean_status_invalid():
    with pytest.raises(ValueError):
        clean_status("Holiday")

def test_percent_normal():
    assert attendance_percent(45, 60) == 75.0

def test_percent_zero_total():
    assert attendance_percent(0, 0) == 0

def test_percent_edge_invalid():
    with pytest.raises(ValueError):
        attendance_percent(70, 60)

def test_email_valid():
    assert is_valid_email("shirisha@gmail.com") == True

def test_email_invalid():
    assert is_valid_email("shirisha") == False
