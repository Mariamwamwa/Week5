from django.db import models

class Student(models.Model):
    COURSE_CHOICES = [
        ('BSIT', 'BSIT'),
        ('BSIE', 'BSIE'),
        ('BSHRM', 'BSHRM'),
    ]

    YEAR_CHOICES = [
        (1, 'First Year'),
        (2, 'Second Year'),
        (3, 'Third Year'),
    ]

    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    course = models.CharField(max_length=10, choices=COURSE_CHOICES)
    year_level = models.IntegerField(choices=YEAR_CHOICES)
    email = models.EmailField(blank=True, null=True)
    def __str__(self):
        return f"{self.name} ({self.course})"