
from django import forms
from .models import Course


class CourseForm(forms.ModelForm):

    class Meta:
        model = Course

        fields = [
            'title',
            'description',
            'categories',
            'level',
            'price',
        ]

    def clean_title(self):
        title = self.cleaned_data.get('title')

        if len(title.strip()) < 5:
            raise forms.ValidationError(
                "Course title must contain at least 5 characters."
            )

        if len(title.strip()) > 100:
            raise forms.ValidationError(
                "Course title cannot exceed 100 characters."
            )

        return title.strip()

    def clean_description(self):
        description = self.cleaned_data.get('description')

        if len(description.strip()) < 20:
            raise forms.ValidationError(
                "Course description must contain at least 20 characters."
            )

        return description.strip()

    def clean(self):
        cleaned_data = super().clean()

        title = cleaned_data.get('title')
        description = cleaned_data.get('description')

        if title and description:
            if title.lower() == description.lower():
                raise forms.ValidationError(
                    "Course title and description cannot be identical."
                )

        return cleaned_data
