from django.db import models
from django.contrib.auth.models import AbstractUser
from decimal import Decimal
# Create your models here.

class User(AbstractUser):
    phone=models.CharField(max_length=20,unique=True)

class Profile(models.Model):
    GENDER_CHOICES=(
        ('male','male'),
        ('female','female')
    )

    GOAL_CHOICES=(
        ('weight_loss','weight_loss'),
        ('weight_gain','weight_gain'),
        ('maintenance','maintenance')
    )

    ACTIVITY_LEVEL_CHOICES=(
        ('sedentary','sedentary'),
        ('light','light'),
        ('medium','medium'),
        ('active','active'),
        ('very_active','very_active')

    )

    owner=models.OneToOneField(User,on_delete=models.CASCADE,related_name="user_profile")
    gender=models.CharField(max_length=20,choices=GENDER_CHOICES)
    age=models.IntegerField()
    weight=models.DecimalField(max_digits=5,decimal_places=2,help_text="weight in kg")
    height=models.DecimalField(max_digits=5,decimal_places=2,help_text="height in cm")
    profile_pic=models.ImageField(upload_to="profile_pic",null=True,blank=True)
    goal=models.CharField(max_length=30,choices=GOAL_CHOICES)
    activity_level=models.CharField(max_length=30,choices=ACTIVITY_LEVEL_CHOICES)
    # BMI=weight/height in meter
    BMI=models.DecimalField(max_digits=6,decimal_places=2,null=True,blank=True)
    daily_calorie_goal=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    created_date=models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.owner.first_name}'s profile"

    def save(self,*args,**kwargs):
        weight=self.weight
        height=self.height
        height_in_meter=self.height/100
        age=self.age
        BMI=weight/height_in_meter**2
        self.BMI=BMI

        #BMR
        if self.gender=="male":
            BMR=(10*weight) + (Decimal(6.25)* height) - (5*age) + 5
        elif self.gender=="female":
            BMR=(10*weight) + (Decimal(6.25)*height) - (5*age) - 161

        activity_factors={
            "sedentary": Decimal('1.2'),
            "light": Decimal('1.375'),
            "medium": Decimal('1.55'),
            "active": Decimal('1.725'),
             "very_active": Decimal('1.9')

            }
        factors=activity_factors.get(self.activity_level)
        tdee=BMR*(Decimal(factors))

        if self.goal=="maintenance":
            self.daily_calorie_goal=tdee
        elif self.goal=="weight_loss":
            self.daily_calorie_goal=tdee - 500
        elif self.goal=="weight_gain":
            self.daily_calorie_goal=tdee + 500
        return super().save(*args,**kwargs)    

class Foodlog(models.Model):
    MEAL_CHOICE=(
        ("breakfast","breakfast"),
        ("lunch","luch"),
        ("dinner","dinner"),
        ("snack","snack")
    )
    
    owner=models.ForeignKey(User,on_delete=models.CASCADE,related_name="user_foodlog")
    title=models.CharField(max_length=100)
    meal_type=models.CharField(max_length=50,choices=MEAL_CHOICE,null=True,blank=True)
    image=models.ImageField(upload_to="food_log",null=True,blank=True)
    calorie=models.DecimalField(max_digits=10,decimal_places=2)
    quantity=models.CharField(max_length=30,null=True,blank=True)
    added_date=models.DateField(auto_now_add=True)
    updated_date=models.DateField(auto_now=True)

    def __str__(self):
        return f"{self.owner.first_name}'s foodlog"

    

    