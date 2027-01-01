from rest_framework import serializers
from Dietapp.models import User,Profile,Foodlog
class Userserializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','first_name' ,'last_name','username','email','password','phone']
        read_only_fields=['id']

class Profileserializer(serializers.ModelSerializer):
    class Meta:
        model=Profile
        fields="__all__"
        read_only_fields=['owner','BMI','daily_calorie_goal','created_date']

class FoodLogserializer(serializers.ModelSerializer):
    class Meta:
        model=Foodlog
        fields="__all__"
        read_only_fields=['id','owner','added_date','updated_date']

