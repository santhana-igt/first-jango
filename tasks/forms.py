from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "autofocus": True,
                    "placeholder": "What needs doing?",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "placeholder": "Optional notes",
                    "rows": 3,
                }
            ),
        }
