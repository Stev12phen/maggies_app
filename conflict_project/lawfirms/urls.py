from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('select-case/', views.select_case, name='select_case'),
    path('case/<int:case_id>/', views.case_detail, name='case_detail'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
]