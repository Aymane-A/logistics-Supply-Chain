# Adaptation pédagogique - Membre 1

Ce dossier correspond uniquement au module **Gestion des utilisateurs et des produits**.

## Notions du cours utilisées

- **Classe et objet** : chaque classe décrit un type d'objet du système logistique.
- **`__init__` et `self`** : générés par `@dataclass`, puis complétés par `__post_init__` pour les validations.
- **Attributs d'instance** : les listes sont créées avec `field(default_factory=list)` afin que chaque objet ait sa propre liste.
- **Méthodes** : `add_role`, `add_permission`, `update_price` et `add_contact` modifient les objets.
- **Propriétés** : `full_name`, `user_type`, `label` et `SupplierContact.full_name` sont calculées à la lecture.
- **Encapsulation simple** : les validations sont regroupées dans les classes et les opérations passent par des méthodes.
- **Héritage** : `Admin` et `Employee` héritent de `User`.
- **Polymorphisme** : la propriété `user_type` renvoie une valeur différente selon l'objet réel.
- **Relations UML** : association, composition et hiérarchie de classes sont représentées dans le diagramme.

## Organisation

```text
models/
├── users.py       # User, Admin, Employee, Role, Permission
├── products.py    # Product, Category
└── suppliers.py   # Supplier, SupplierContact
tests/
├── test_users.py
├── test_products.py
└── test_suppliers.py
```

## Rôle des classes

| Classe | Rôle |
|---|---|
| `User` | Classe de base pour un utilisateur. Elle possède des rôles et vérifie les permissions. |
| `Admin` | Spécialisation de `User` représentant un administrateur. |
| `Employee` | Spécialisation de `User` avec un département. |
| `Role` | Regroupe plusieurs permissions. |
| `Permission` | Décrit une action autorisée, par exemple `product.create`. |
| `Category` | Classe une famille de produits et peut avoir une catégorie parente. |
| `Product` | Représente un produit vendu ou stocké par l'entreprise. |
| `Supplier` | Représente un fournisseur et ses informations générales. |
| `SupplierContact` | Représente une personne à contacter chez un fournisseur. |

## Diagramme UML Mermaid

```mermaid
classDiagram
    class User {
        +str first_name
        +str last_name
        +str email
        +str password
        +list~Role~ roles
        +bool is_active
        +str full_name
        +str user_type
        +add_role(role)
        +remove_role(role)
        +has_permission(name) bool
    }
    class Admin {
        +str user_type
    }
    class Employee {
        +str department
        +str user_type
    }
    class Role {
        +str name
        +str description
        +list~Permission~ permissions
        +add_permission(permission)
        +remove_permission(permission)
        +has_permission(name) bool
    }
    class Permission {
        +str name
        +str description
    }
    class Category {
        +str name
        +str description
        +Category parent
    }
    class Product {
        +str sku
        +str name
        +Decimal price
        +Category category
        +str description
        +str unit
        +bool is_active
        +str label
        +update_price(price)
        +activate()
        +deactivate()
    }
    class Supplier {
        +str name
        +str email
        +str phone
        +str address
        +list~SupplierContact~ contacts
        +bool is_active
        +add_contact(contact)
        +remove_contact(contact)
        +activate()
        +deactivate()
    }
    class SupplierContact {
        +str first_name
        +str last_name
        +str email
        +str phone
        +str job_title
        +str full_name
    }

    User <|-- Admin
    User <|-- Employee
    User "0..*" -- "0..*" Role : possède
    Role "1" -- "0..*" Permission : attribue
    Category "0..1" <-- "0..*" Product : classe
    Category "0..1" -- "0..*" Category : parent
    Supplier "1" *-- "0..*" SupplierContact : contient
```

## Vérification

Les tests utilisent `assert`, comme dans le cours, et vérifient les résultats importants :

```bash
python -m pytest -q
```
