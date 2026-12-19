from models.users import Admin, Employee, Permission, Role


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
