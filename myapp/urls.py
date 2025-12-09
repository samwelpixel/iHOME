from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='my_home'),
    path('about/',views.about,name='my_about'),
    path('contact/',views.contact,name='my_contact'),
    path('feature/',views.feature,name='my_feature'),
    path('project/',views.project,name='my_project'),
    path('service/',views.service,name='my_service'),
    path('team/',views.team,name='my_team'),
    path('testimonial/',views.testimonial,name='my_testimonial'),

    # Authentications routes
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
]