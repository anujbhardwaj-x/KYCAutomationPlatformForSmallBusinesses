from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('aadhaar-verify/', views.aadhaar_verify, name='aadhaar_verify'),
    path('upload/', views.upload_document, name='upload'),
]
