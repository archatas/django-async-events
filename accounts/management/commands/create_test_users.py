from django.core.management.base import BaseCommand
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = "Creates 10 test users (user1-user10) with password pass123"

    def handle(self, *args, **options):
        password = "pass123"
        created_count = 0
        existing_count = 0

        for i in range(1, 11):
            username = f"user{i}"

            if User.objects.filter(username=username).exists():
                existing_count += 1
                self.stdout.write(self.style.WARNING(f"User {username} already exists"))
            else:
                User.objects.create_user(
                    username=username, password=password, is_active=True
                )
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f"Created user: {username}"))

        self.stdout.write(
            self.style.SUCCESS(
                f"\nSummary: {created_count} users created, {existing_count} already existed"
            )
        )
        self.stdout.write(self.style.SUCCESS(f"All users have password: {password}"))
