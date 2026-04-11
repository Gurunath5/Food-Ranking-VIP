from django.db import models

class Rank(models.Model):
    name = models.CharField(max_length=50)
    number = models.CharField(max_length=50)
    amount = models.IntegerField()

    instagram = models.CharField(max_length=200, blank=True, null=True)
    photo = models.ImageField(upload_to='vip_photos/', blank=True, null=True)
    vip_token = models.CharField(max_length=200, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name