from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path("", index),
    path("form/", form),
    path("doc/", doc, name="doc"),
    path("verify/", verify),
    path("predict_loan/", predict_loan),
]