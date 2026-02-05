from rest_framework import serializers
from products.models import ElectronicProduct

class ElectronicProductSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    product_id = serializers.CharField()

    product_name = serializers.CharField()

    brand = serializers.CharField()

    category = serializers.CharField()

    price = serializers.IntegerField()

    warranty_period = serializers.IntegerField()

    stock_quantity = serializers.IntegerField()

class UserSerializer(serializers.Serializer):

    id = serializers.CharField(read_only=True)

    username = serializers.CharField()

    email = serializers.EmailField()

    password = serializers.CharField()
