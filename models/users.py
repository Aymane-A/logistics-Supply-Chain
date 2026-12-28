"""User, role and permission models."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable


@dataclass(eq=True)
class Permission:
    """An action that can be granted to a role."""

    name: str
    description: str = ""

    def __post_init__(self) -> None:
        self.name = self.name.strip()
        if not self.name:
            raise ValueError("Permission name cannot be empty")


@dataclass
class Role:
    """A named group of permissions."""

    name: str
    description: str = ""
    permissions: list[Permission] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.name = self.name.strip()
        if not self.name:
            raise ValueError("Role name cannot be empty")

    def add_permission(self, permission: Permission) -> None:
        if permission not in self.permissions:
            self.permissions.append(permission)

    def remove_permission(self, permission: Permission) -> None:
        if permission in self.permissions:
            self.permissions.remove(permission)

    def has_permission(self, permission_name: str) -> bool:
        return any(permission.name == permission_name for permission in self.permissions)


@dataclass
class User:
    """Base user of the application."""

    first_name: str
    last_name: str
    email: str
    password: str
    roles: list[Role] = field(default_factory=list)
    is_active: bool = True

    def __post_init__(self) -> None:
        self.first_name = self.first_name.strip()
        self.last_name = self.last_name.strip()
        self.email = self.email.strip().lower()
        if not self.first_name or not self.last_name:
            raise ValueError("First and last names cannot be empty")
        if "@" not in self.email:
            raise ValueError("A valid email address is required")
        if not self.password:
            raise ValueError("Password cannot be empty")

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    @property
    def user_type(self) -> str:
        """Textual type used to illustrate polymorphism in the project."""

        return "Utilisateur"

    def add_role(self, role: Role) -> None:
        if role not in self.roles:
            self.roles.append(role)

    def remove_role(self, role: Role) -> None:
        if role in self.roles:
            self.roles.remove(role)

    def has_permission(self, permission_name: str) -> bool:
        return any(role.has_permission(permission_name) for role in self.roles)


@dataclass
class Admin(User):
    """User with administrative privileges."""

    def __post_init__(self) -> None:
        super().__post_init__()
        self.is_active = True

    @property
    def user_type(self) -> str:
        return "Administrateur"


@dataclass
class Employee(User):
    """User belonging to the company's staff."""

    department: str = ""

    def __post_init__(self) -> None:
        super().__post_init__()
        self.department = self.department.strip()

    @property
    def user_type(self) -> str:
        return "Employé"


def user_has_any_permission(user: User, permission_names: Iterable[str]) -> bool:
    """Return whether a user has at least one permission in ``permission_names``."""

    return any(user.has_permission(name) for name in permission_names)
