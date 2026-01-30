

from .models import *
from rest_framework import serializers


class BusSerializer(serializers.ModelSerializer):

    class Meta:
        model = BusModelClass
        fields = '__all__'

        