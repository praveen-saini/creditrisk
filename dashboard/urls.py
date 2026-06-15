from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),

    path('dashboard/', views.home_view, name='home'),

    path('blog/', views.blog_view, name='blog'),
    path('blog/<str:filename>/', views.blog_detail, name='blog_detail'),

    path('data/', views.datasets_view, name='data'),
    path('data/<str:filename>/', views.dataset_detail, name='data_detail'),

    path("insights/", views.insights, name="insights"),

    path('logout/', views.logout_view, name='logout'),

    path('register/', views.register_view, name='register'),
]
