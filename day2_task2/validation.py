def validate_department_id(department_id):

    if not department_id.isdigit():
        print("Error: Please enter a valid numeric Department ID.")
        return False

    if int(department_id) <= 0:
        print("Error: Department ID must be greater than zero.")
        return False

    print("Valid Department ID!")
    return True


department_id = input("Enter Department ID: ")

validate_department_id(department_id)