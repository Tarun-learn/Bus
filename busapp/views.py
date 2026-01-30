from django.shortcuts import render


from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins

from .models import *
from .serializer import *


class BusGenricView(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    GenericViewSet
):
    queryset = BusModelClass.objects.all()
    serializer_class = BusSerializer


