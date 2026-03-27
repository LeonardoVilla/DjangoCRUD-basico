# CRUD de Alunos com Django

Projeto Django (ORM + camada de serviços) para cadastro de alunos com autenticação e autorização em 3 níveis usando SQLite.

## Requisitos

- Python 3.12+

## Como executar

1. Criar e ativar virtualenv:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instalar dependências:

```powershell
python -m pip install --upgrade pip
python -m pip install Django>=5.1
```

3. Aplicar migrações:

```powershell
python manage.py makemigrations
python manage.py migrate
```

4. Criar grupos e permissões dos 3 níveis:

```powershell
python manage.py bootstrap_roles
```

5. Criar superusuário:

```powershell
python manage.py createsuperuser
```

6. Iniciar aplicação:

```powershell
python manage.py runserver
```

## Níveis de acesso

- `viewer`: visualizar lista e detalhes.
- `staff`: visualizar, criar e editar.
- `admin`: visualizar, criar, editar e excluir.

Os grupos são criados automaticamente pelo comando `bootstrap_roles`.

## Boas práticas aplicadas

- Uso de ORM Django no modelo `Student`.
- Camada de serviço em `students/services/student_service.py`.
- Autorização por permissões e grupos nativos do Django.
- Separação de responsabilidades entre `forms`, `views`, `services` e `templates`.
