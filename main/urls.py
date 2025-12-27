from django.urls import path

from main.views import home


urlpatterns = [
    path('', view=home, name='search')
]