from HR import views
from django.urls import path

urlpatterns = [

path('HR_dashboard/', views.HR_dashboard, name='HR_dashboard'),

]

