"""
URL configuration for Dietplanner project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Dietapp import views
from rest_framework.authtoken import views as authview
from rest_framework_simplejwt.views import TokenRefreshView,TokenObtainPairView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('user',views.UserregisterView.as_view()),
    path('login',authview.obtain_auth_token),
    path('profile',views.ProfileCreatView.as_view()),
    path('profile/detail/<int:pk>',views.ProfileRetrieveUpadte.as_view()),
    path('food/log',views.FoodLogCreateListView.as_view()),
    path('food/scan',views.FoodLogScanView.as_view()),
    path('food/dietplan',views.DietPlanView.as_view()),
    path('food/summary',views.SummaryView.as_view()),
    path('jwt/token',TokenObtainPairView.as_view()),
    path('jwt/refresh/token',TokenRefreshView.as_view()),

     



]