from django.urls import path
from rcb.views import *
app_name="stst"
urlpatterns=[
    path('captain/',captain,name="captain"),
]