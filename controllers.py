
from validators import InputValidator


class UserController:

    def create_user(self, name, age):

        is_valid, message = InputValidator.validate_name(name)

        if not is_valid:
            return {"success": False, "message": message}

        is_valid, message = InputValidator.validate_age(age)

        if not is_valid:
            return {"success": False, "message": message}

        return {
            "success": True,
            "message": "User created successfully!",
            "user": {
                "name": name.strip(),
                "age": int(age)
            }
        }
