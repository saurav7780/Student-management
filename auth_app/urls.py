from django.urls import path
from .views import register_form, login_v, logout_v

urlpatterns=[
    path('register/',register_form,name='register_form_url'),
    path('login/',login_v,name='login_v_url'),
    path('logout/',logout_v,name='logout_v_url')

]
