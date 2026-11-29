from django.db import models


class Expense(models.Model):
    session_key = models.CharField(max_length=40, db_index=True, default='')
    name = models.CharField(max_length=200)
    amount = models.IntegerField()
    category = models.CharField(max_length=200)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name