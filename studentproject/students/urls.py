from django.urls import path
from . import views   # ✅ IMPORTANT: dot means current app

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.add_student, name='add'),
    path('delete/<int:id>/', views.delete_student, name='delete'),
    path('update/<int:id>/', views.update_student, name='update'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]