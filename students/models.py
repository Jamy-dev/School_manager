from django.db import models


class Student(models.Model):
    first_name = models.CharField("prénom", max_length=100)
    last_name = models.CharField("nom", max_length=100)
    email = models.EmailField("email", unique=True)
    classe = models.CharField("classe", max_length=10)
    active = models.BooleanField("actif", default=True)
    birth_date = models.DateField("date de naissance", null=True, blank=True)
    phone = models.CharField("téléphone", max_length=20, blank=True, default="")
    created_at = models.DateTimeField("inscrit le", auto_now_add=True)

    class Meta:
        ordering = ["id"]
    def __str__(self):
        return f"{self.first_name} {self.last_name}"