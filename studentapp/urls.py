from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_student, name='add_student'),
    path('edit/<int:id>/',views.edit_student),
    path('delete/<int:id>/', views.delete_student),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
]