from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Taguri pentru organizarea notițelor
class Tag(models.Model):
    name = models.CharField(max_length=32, unique=True)
    color = models.CharField(max_length=9, default="#E5E7EB")  # culoare hex sau Tailwind

    def __str__(self):
        return self.name


# Modelul principal de notiță
class Note(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')
    title = models.CharField(max_length=120)
    content = models.TextField(blank=True)
    is_pinned = models.BooleanField(default=False)
    color = models.CharField(max_length=9, default="#FFFFFF")
    tags = models.ManyToManyField(Tag, blank=True, related_name='notes')

    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_pinned', '-updated_at']

    def __str__(self):
        return self.title
