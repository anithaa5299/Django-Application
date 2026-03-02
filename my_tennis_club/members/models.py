from django.db import models

class Member(models.Model):
    first_name=models.CharField(max_length=255)
    last_name=models.CharField(max_length=255)
    phone_num=models.IntegerField(null=True)
    join_date=models.DateField(null=True)
    
    # def __str__(self):
    #     return f'{self.first_name} {self.last_name}'