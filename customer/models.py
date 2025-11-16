from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Page(models.Model):
    owner = models.OneToOneField(User, on_delete=models.CASCADE, related_name='page', null=True, blank=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='pages/', null=True, blank=True)
    instagram_link = models.URLField(max_length=200, null=True, blank=True)
    whatsapp_number = models.CharField(max_length=15, null=True, blank=True)

    def __str__(self):
        return self.title
    

