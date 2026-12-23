
from django.db import models
from courses.models import Course


class LearningMaterial(models.Model):

    MATERIAL_TYPES = [
        ('pdf', 'PDF'),
        ('video', 'Video'),
        ('document', 'Document'),
        ('link', 'External Link'),
    ]

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='materials'
    )

    title = models.CharField(max_length=200)

    material_type = models.CharField(
        max_length=20,
        choices=MATERIAL_TYPES
    )

    resource_url = models.URLField(max_length=500)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
