from models.users import Admin, Employee, Permission, Role
from models.users import User
from services.user_service import UserService


def test_user_role_permission_flow() -> None:
    permission = Permission("product.create")
    role = Role("Catalog manager")
    role.add_permission(permission)
    user = Employee(" Sara ", "Amrani", "SARA@EXAMPLE.COM", "secret", department="Purchasing")
    user.add_role(role)

    assert user.email == "sara@example.com"
    assert user.full_name == "Sara Amrani"
    assert user.has_permission("product.create")


def test_admin_is_active_by_default() -> None:
    admin = Admin("A", "Admin", "admin@example.com", "secret", is_active=False)
    assert admin.is_active


def test_user_type_is_polymorphic() -> None:
    users = [
        Admin("A", "Admin", "admin@example.com", "secret"),
        Employee("E", "Employee", "employee@example.com", "secret"),
    ]

    assert [user.user_type for user in users] == ["Administrateur", "Employé"]


def test_user_service():

    service = UserService()

    user = User(
        "Ali",
        "Amrani",
        "ali@test.com",
        "123456"
    )

    service.add_user(user)

    assert service.get_user("ali@test.com") == user
    assert len(service.get_all_users()) == 1

    service.deactivate_user("ali@test.com")
    assert user.is_active is False

    assert len(service.get_active_users()) == 0

    service.activate_user("ali@test.com")
    assert user.is_active is True

    assert len(service.get_active_users()) == 1
