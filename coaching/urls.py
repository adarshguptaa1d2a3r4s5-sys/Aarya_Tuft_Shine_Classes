from django.urls import path
from . import views

app_name = 'coaching'

urlpatterns = [
    path('', views.home, name='home'),
    path('admission/', views.admission_form, name='admission_form'),
    path('admission/success/', views.admission_success, name='admission_success'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/class/<int:class_num>/', views.class_content, name='class_content'),
    path('contact/', views.contact, name='contact'),
]
