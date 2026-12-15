from django.urls import path
from . import views

urlpatterns = [

    # SHOW pages (GET requests)
    # path('signup/', views.signup_page, name='signup_page'),
    path('signup_verification/', views.signup_verification,  name='signup_verification'),
    path('login_verification/', views.login_verification,  name='login_verification'),
    path('signup_user/', views.signup_user,  name='signup_user'),
    path('login_user/', views.login_user,  name='login_user'),

    # Rendering Pages    
    path('home/', views.home_page,  name='home_page'),
    path('login/', views.login_page,  name='login_page'),
    path('signup/', views.signup_page,  name='signup_page'),
    path('django_setup_page/',  views.django_setup_page,  name='django_setup_page'),
    path('mvt_pattern_page/',  views.mvt_pattern_page,  name='mvt_pattern_page'),
    path('django_models_page/',  views.django_models_page,  name='django_models_page'),
    path('django_orm_methods_page/',  views.django_orm_methods_page,  name='django_orm_methods_page'),
    path('django_rest_framework_page/',  views.django_rest_framework_page,  name='django_rest_framework_page'),
    path('django_token_authentication_page/',  views.django_token_authentication_page,  name='django_token_authentication_page'),
]