from django.shortcuts import render
from rest_framework.generics import CreateAPIView,RetrieveAPIView,UpdateAPIView,ListAPIView
from Dietapp.serializers import Userserializer,Profileserializer,FoodLogserializer
from Dietapp.models import User,Profile,Foodlog
from rest_framework import authentication,permissions
from rest_framework.exceptions import ValidationError
from Dietapp.permission import HasProfile
from datetime import timedelta, datetime,date
from rest_framework.views import APIView
from Dietapp.utility import scan_image,generate_diet_plan
from django.db.models import Sum
from rest_framework.response import Response
from rest_framework_simplejwt import authentication as jwtauthentication
# Create your views here.

class UserregisterView(CreateAPIView):
    serializer_class=Userserializer
    # to hash the password by overwrite create
    def perform_create(self, serializer):
        return User.objects.create_user(**serializer.validated_data)
class ProfileCreatView(CreateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=Profileserializer

    def perform_create(self, serializer):
        if Profile.objects.filter(owner=self.request.user).exists():
            raise ValidationError({"msg":"User already have a progile "})
        serializer.save(owner=self.request.user)

class ProfileRetrieveUpadte(RetrieveAPIView,UpdateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,HasProfile]
    serializer_class=Profileserializer
    #to reterieve the detail of user
    queryset=Profile.objects.all()
    
    # def get_queryset(self):
    # return Profile.objects.filter(owner=self.request.user)
    # Now DRF can only retrieve or update the profile belonging to the logged-in user.
    



class FoodLogCreateListView(CreateAPIView,ListAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,HasProfile]
    serializer_class=FoodLogserializer
    queryset = Foodlog.objects.all()

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    def get_queryset(self):
        params=(self.request.query_params)
        today=datetime.today()
        if params:
            if 'filtertype' in params:
                if params['filtertype']=='today':
                    return Foodlog.objects.filter(owner=self.request.user,added_date=today)
                elif  params['filtertype']=='yesterday':
                    yesterday=today -timedelta(days=1)
                    return Foodlog.objects.filter(owner=self.request.user,added_date=yesterday)
                elif  params['filtertype']=='lastweek':
                    start_date=today -timedelta(days=7)
                    return Foodlog.objects.filter(owner=self.request.user,added_date__gte=start_date)
                elif 'start_date' and end_date in params:
                    start_date=params['start_date']
                    end_date=params['end_date']
                    return Foodlog.objects.filter(owner=self.request.user,added_date__gte=start_date,added_date__lte=end_date)
        return Foodlog.objects.filter(owner=self.request.user)

class FoodLogScanView(APIView): 
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def post (self,request,*args,**kwargs):
        try:
            print(request.data)
            image=request.data.get("image")#get input adta
            res=scan_image(image)#call the utility fun
            food_name=res.get("food_name")
            meal_type=res.get("meal_type")
            calorie=res.get("calorie")
            res =Foodlog.objects.create(owner=request.user,title=food_name,meal_type=meal_type,calorie=calorie)
            serializer=FoodLogserializer(res)
            return Response(serializer.data)
        except:
             return Response("something went wrong")

class DietPlanView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def post(self,request,*args,**kwargs):
        profile=request.user.user_profile
        age=profile.age
        gender=profile.gender
        weight=profile.weight
        goal=request.data.get("goal")
        duration=request.data.get("duration")
        target_weight=request.data.get("target_weight")
        res=generate_diet_plan(age,gender,weight,goal,duration,target_weight)
        return Response(res)


# this view jwt authentication :
class SummaryView(APIView):
    #  authentication_classes=[authentication.TokenAuthentication]
     authentication_classes=[jwtauthentication.JWTAuthentication]
     permission_classes=[permissions.IsAuthenticated]

     def get(self,request,*args,**kwargs):
        today=date.today()
        key="daily_calorie_goal"
        Profile=request.user.user_profile
        calorie=Profile.daily_calorie_goal
        params=self.request.query_params
        if 'filtertype' in params:
            if params['filtertype']=='today':
                qs=Foodlog.objects.filter(owner=request.user,added_date=today)
            elif params['filtertype']=='yesterday':
                yesterday=today-timedelta(days=1)
                qs=Foodlog.objects.filter(owner=request.user,added_date=yesterday)
                daily_calorie_goal=daily_calorie_goal*7
            elif params['filtertype']=='lastweek':
                startdate=today-timedelta(days=7)
                qs=Foodlog.objects.filter(owner=request.user,added_date__gte=startdate)


                 
        consumed_calorie=qs.aggregate(total=Sum("calorie")).get("total") or 0
        meal_type=qs.values("meal_type").annotate(total=Sum("calorie"))
        remaining_calorie=calorie-consumed_calorie
        return Response({key:calorie,"consumed_calorie":consumed_calorie,"Remaining_calorie":remaining_calorie,
                         "meal_based_calories":meal_type})