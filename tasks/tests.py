from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskViewsTests(TestCase):
    def test_task_list_renders_empty_state(self):
        response = self.client.get(reverse("task-list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No tasks yet")

    def test_create_task(self):
        response = self.client.post(
            reverse("task-list"),
            {"title": "Ship Django app", "description": "Push it to GitHub"},
        )

        self.assertRedirects(response, reverse("task-list"))
        self.assertTrue(Task.objects.filter(title="Ship Django app").exists())

    def test_toggle_task(self):
        task = Task.objects.create(title="Write tests")

        response = self.client.post(reverse("task-toggle", args=[task.pk]))

        self.assertRedirects(response, reverse("task-list"))
        task.refresh_from_db()
        self.assertTrue(task.completed)

    def test_delete_task(self):
        task = Task.objects.create(title="Remove me")

        response = self.client.post(reverse("task-delete", args=[task.pk]))

        self.assertRedirects(response, reverse("task-list"))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())
