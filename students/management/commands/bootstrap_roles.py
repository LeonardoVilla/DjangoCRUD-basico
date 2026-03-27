from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Cria os grupos viewer, staff e admin com permissões do CRUD de alunos.'

    ROLE_PERMS = {
        'viewer': ['view_student'],
        'staff': ['view_student', 'add_student', 'change_student'],
        'admin': ['view_student', 'add_student', 'change_student', 'delete_student'],
    }

    def handle(self, *args, **options):
        for role_name, codename_list in self.ROLE_PERMS.items():
            group, _ = Group.objects.get_or_create(name=role_name)
            permissions = Permission.objects.filter(codename__in=codename_list)
            group.permissions.set(permissions)
            self.stdout.write(self.style.SUCCESS(f'Grupo "{role_name}" atualizado.'))
