from rest_framework import routers
from .views import BlogViewSet
from django.urls import path
from . import views

router = routers.DefaultRouter()
router.register(r'blogs', BlogViewSet)

urlpatterns = [
    path('', views.blog_list, name='blog_list'),
    path('add/', views.add_blog, name='add_blog'),
]

urlpatterns += router.urls
