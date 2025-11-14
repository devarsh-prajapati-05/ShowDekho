from django.db import models

# Create your models here.

class Role(models.Model):
    name= models.CharField(max_length=255)

    def __str__(self):
        return self.name

class User(models.Model):
    name=models.CharField(max_length=255)
    email=models.EmailField(max_length=255)
    password = models.TextField()
    role = models.ForeignKey(
        to=Role,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.email
