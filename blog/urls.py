from django.urls import path
from . import views, include
urlpatterns= [
    path('blog/',views.about),
]