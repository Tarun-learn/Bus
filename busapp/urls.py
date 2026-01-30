
from django.urls import path,include

from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register('bus', BusGenricView)

urlpatterns = [
    path('',include(router.urls)),
]