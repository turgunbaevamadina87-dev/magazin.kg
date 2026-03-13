from rest_framework import serializers
from .models import Category, Product

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.ReadOnlyField(source='category.name')

    class Meta:
        model = Product
        fields = ['id', 'title', 'price', 'category', 'category_name', 'created_at']

class CategorySerializer(serializers.ModelSerializer):
    # Позволяет видеть список товаров прямо внутри категории
    products = ProductSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'products']