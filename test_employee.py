from employeedet import employee_details

def test_employee_details():
    expected_output = (
        "Employee Name: furkan\n"
        "Employee ID: 144\n"
        "Employee Department: IT\n"
        "Employee Salary: 55000\n"
    )

    result = employee_details("furkan", "144", "IT", "55000")
    assert result == expected_output