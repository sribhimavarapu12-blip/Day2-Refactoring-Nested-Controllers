
class InputValidator:

    @staticmethod
    def validate_name(name):
        if not name:
            return False, "Name cannot be empty."

        if not name.strip():
            return False, "Name cannot contain only spaces."

        return True, "Name is valid."

    @staticmethod
    def validate_age(age):
        if not str(age).isdigit():
            return False, "Age must be a number."

        age = int(age)

        if age <= 0 or age > 120:
            return False, "Age must be between 1 and 120."

        return True, "Age is valid."
