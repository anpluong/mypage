from django.urls import path
from .views import generate_xid_api

urlpatterns = [
    path("generate-xid/", generate_xid_api, name="generate_xid_api"),
]