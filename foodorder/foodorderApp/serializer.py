# serializers.py

from rest_framework import serializers
from foodorderApp.models import Customer, Order ,MenuItem


class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = '__all__'
        # exclude=['image']
        def validate_image(self, value):
            if not value:
                raise serializers.ValidationError("Upload a valid image.")
            if not value.content_type.startswith('image/'):
                raise serializers.ValidationError("Uploaded file is not an image.")
            return value

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['email', 'name', 'street', 'postal_code', 'city']

class OrderSerializer(serializers.ModelSerializer):
    customer = CustomerSerializer()
    
    class Meta:
        model = Order
        fields = ['customer', 'items']

    def create(self, validated_data):
        customer_data = validated_data.pop('customer')
     
        customer, created = Customer.objects.get_or_create(**customer_data)
        order = Order.objects.create(customer=customer, **validated_data)
        return order
