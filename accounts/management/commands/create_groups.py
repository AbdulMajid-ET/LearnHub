
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group


class Command(BaseCommand):
    help = "Create LearnHub user groups"

    def handle(self, *args, **kwargs):

        group_names = [
            "Admin",
            "Instructor",
            "Student",
        ]

        for name in group_names:
            group, created = Group.objects.get_or_create(
                name=name
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"{name} group created successfully"
                    )
                )
            else:
                self.stdout.write(
                    f"{name} group already exists"
                )



'''
    Understand this code
    - BaseCommand: Allows us to create custom Django terminal commands.
    - Group: Django's built-in Group model.
    - get_or_create(): Finds an existing group or creates one if it doesn't exist.
    - self.style.SUCCESS(): Displays a success message in the terminal.
    The important part is get_or_create().

    If you run the command multiple times, Django won't create duplicate groups.
'''
