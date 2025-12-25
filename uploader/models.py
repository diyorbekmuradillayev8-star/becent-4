from django.db import models

class ImageDescription(models.Model):
    description = models.CharField(max_length=255)
    image = models.ImageField(upload_to='images/')
