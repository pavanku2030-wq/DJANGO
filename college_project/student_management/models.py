from django.db import models

class Student(models.Model):
    usn = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    grade = models.CharField(max_length=2)

    def __str__(self):
        return self.name