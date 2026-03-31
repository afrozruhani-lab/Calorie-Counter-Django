from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class UserProfileModel(models.Model):
    GENDERS=[
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]
    users=models.OneToOneField(User, on_delete=models.CASCADE, null=True, related_name='profile_user')
    Name=models.CharField(max_length=100, null=True)
    Age=models.PositiveIntegerField(null=True)
    Gender=models.CharField(choices=GENDERS, max_length=50, null=True)
    Height=models.FloatField(null=True, help_text='Height in CM')
    Weight=models.FloatField(null=True, help_text='Weight in KG')

    def __str__(self):
        return self.Name

class DailyConsumedCalorieModel(models.Model):
    users=models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_daily_consumed_calorie')
    Item_name=models.CharField(max_length=200, null=True)
    Calorie_consumed=models.FloatField(null=True)
    date=models.DateField(null=True)


    def __str__(self):
        return f'{self.users.username}-{self.Item_name}-{self.Calorie_consumed}'
    

class TotalConsumedModel(models.Model):
    users=models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_total_consumed')
    total_calories=models.FloatField(null=True)
    date=models.DateField(null=True)

    def __str__(self):
        return f'{self.users.username}-{self.total_calories}-{self.date}'

