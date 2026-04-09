from django.db import models

class Student(models.Model):
    usn = models.CharField(max_length=10)
    name = models.CharField(max_length=100)
    company_name = models.CharField(max_length=100)

    def __str__(self):
        return self.name