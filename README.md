# CRUD de Alunos com Django

Projeto Django (ORM + camada de serviços) para cadastro de alunos com autenticação e autorização em 3 níveis usando SQLite.
https://django-crud-basico.onrender.com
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

## Deploy na Render

Este projeto já está preparado para deploy na Render com:

- `render.yaml` (Blueprint da infraestrutura)
- `build.sh` (instala dependências, aplica migrações, coleta estáticos e cria grupos)
- `gunicorn` + `whitenoise`
- suporte a PostgreSQL via `DATABASE_URL`

### Passo a passo

1. Faça push das alterações para o GitHub.
2. Na Render, clique em **New +** > **Blueprint**.
3. Selecione este repositório.
4. A Render criará automaticamente:
	- um Web Service Django
	- um banco PostgreSQL
5. Após o deploy, atualize os valores:
	- `ALLOWED_HOSTS` com o domínio gerado pela Render
	- `CSRF_TRUSTED_ORIGINS` com `https://SEU-DOMINIO.onrender.com`

### Variáveis de ambiente usadas

- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`
- `CSRF_TRUSTED_ORIGINS`
- `DATABASE_URL`

### Observação

Em produção, evite SQLite. Use PostgreSQL (já previsto no `render.yaml`).
