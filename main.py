
from controllers import UserController


class BackendRouter:

    def __init__(self):
        self.user_controller = UserController()

    def handle_request(self, request):
        if request.get("action") == "create_user":
            return self.user_controller.create_user(
                request.get("name"),
                request.get("age")
            )

        return {
            "success": False,
            "message": "Invalid action. Please try again."
        }


if __name__ == "__main__":

    router = BackendRouter()

    print("=== User Management System ===")

    name = input("Enter your name: ")
    age = input("Enter your age: ")

    request = {
        "action": "create_user",
        "name": name,
        "age": age
    }

    response = router.handle_request(request)

    print("\nResponse:")
    print(response)
