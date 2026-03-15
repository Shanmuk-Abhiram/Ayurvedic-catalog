from django.db import models

class Medicine(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    ingredients = models.TextField()
    uses = models.TextField()
    dosage = models.CharField(max_length=100)
    manufacturer = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Herb(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=200)
    benefits = models.TextField()
    usage = models.TextField()
    origin = models.CharField(max_length=200)

    def __str__(self):
        return self.name

