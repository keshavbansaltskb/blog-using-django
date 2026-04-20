from django.db import models
import uuid
import os
# Create your models here.

class Category(models.Model):
    category = models.CharField(max_length=50)

    def __str__(self):
        return self.category


def topic_image_upload_path(instance, filename):
    extension = '.jpg'
    filename = f"{instance.unique_id}{extension}"
    return os.path.join('images', filename)

class Topic(models.Model):
    unique_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    topic_title = models.CharField(max_length=100)
    short_description = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey('Category', on_delete=models.CASCADE)
    image = models.ImageField(upload_to=topic_image_upload_path)

    def __str__(self):
        return self.topic_title