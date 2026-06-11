from django.db import models
from django.contrib.auth import get_user_model
User=get_user_model()

class Food(models.Model):
    def __str__(self):
        return self.name
        
    name=models.CharField(max_length=35)
    describation=models.TextField(max_length=10000)
    image=models.ImageField()
    carb=models.FloatField()
    protein=models.FloatField()
    fat=models.FloatField()
    calories=models.FloatField()
    base=models.FloatField()
    
    
class Box(models.Model):
    def __str__(self):
        return self.user.username
    
    name=models.CharField(max_length=20)
    
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    food=models.ManyToManyField(Food)
    amount=models.JSONField(default=dict)

class BoxState(models.Model):
    def __str__(self):
        return self.box.name

    user=models.ForeignKey(User,on_delete=models.CASCADE)
    box=models.ForeignKey(Box,on_delete=models.CASCADE)
    
    calories=models.FloatField()
    carb=models.FloatField()
    protein=models.FloatField()
    fat=models.FloatField()
    


