from django.db import models
from django.contrib.auth.models import User
from PIL import Image


class Portfolio(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="portfolios")
    title = models.CharField(max_length=100)  # e.g. "Runway Shoot - Milan 2025"
    description = models.TextField(max_length=500, blank=True)  # optional longer details
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if self.photo:
            img = Image.open(self.photo.path)

            max_size = (800, 800)  # bigger than tweets, since portfolio images should look good
            if img.height > 1200 or img.width > 1200:
                img.thumbnail(max_size)
                img.save(self.photo.path)

    def __str__(self):
        return f'{self.user.username} - {self.title}'
