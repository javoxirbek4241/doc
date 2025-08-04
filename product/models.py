from django.db import models

class TrainingCenter(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    opened_at = models.DateField()

    def __str__(self):
        return self.name
