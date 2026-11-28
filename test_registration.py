
from registration import calculate_fee

def test_student_fee():
    assert calculate_fee("Student", 2) == 200

def test_faculty_fee():
    assert calculate_fee("Faculty", 3) == 600

def test_industry_fee():
    assert calculate_fee("Industry", 2) == 1000
