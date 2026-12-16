
from django.db import models
from django.conf import settings


class Task(models.Model):
    title = models.CharField(max_length=200)

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('in_progress', 'In Progress'),
            ('completed', 'Completed'),
        ],
        default='pending'
    )

    priority = models.CharField(
        max_length=10,
        choices=[
            ('high', 'High'),
            ('medium', 'Medium'),
            ('low', 'Low'),
        ],
        default='medium'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    due_date = models.DateField(null=True, blank=True)

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tasks'
    )


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    bio = models.TextField(blank=True)

    phone_number = models.CharField(
        max_length=20,
        blank=True
    )


class Category(models.Model):
    name = models.CharField(max_length=100)

    tasks = models.ManyToManyField(
        'Task',
        related_name='categories',
        blank=True
    )

    def __str__(self):
        return self.name
