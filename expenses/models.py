from django.db import models
from django.contrib.auth.models import User

class Expenses (models.Model):
    Category_Choices = [
        ('FD','Food'),
        ('TVL','Travel'),
        ('SHP','Shopping'),
        ('BL','Bill'),
        ('OTH','Others'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.IntegerField()
    category = models.CharField(max_length=20, choices = Category_Choices)
    date = models.DateField()

    def __str__(self):
        return f'{self.user.username} - {self.amount}'