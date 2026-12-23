
from django import forms
from django.forms import inlineformset_factory

from courses.models import Course
from .models import LearningMaterial


LearningMaterialFormSet = inlineformset_factory(
    Course,
    LearningMaterial,
    fields=[
        'title',
        'material_type',
        'resource_url',
    ],
    extra=2,
    can_delete=True
)
