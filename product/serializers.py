from rest_framework import serializers
from product.models import Category, Product


class SimpleChildSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']


class CategorySerializer(serializers.ModelSerializer):
    children = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = [
            'id',
            'name',
            'children',
            'slug',
            'image',
            'parent',
            'is_active',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['slug']

    def get_children(self, obj):
        children = obj.children.filter(is_active=True)
        if children.exists():

            return SimpleChildSerializer(children, many=True).data
        return []


class ProductSerializer(serializers.ModelSerializer):
    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all()
    )      # GET uchun
    # category_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'category',     # GET da to'liq kategoriya ko'rsatadi
            'category_id',  # POST da faqat id qabul qiladi ← qo'shildi
            'price',
            'description',
            'image',
            'is_active',
            'created_at',
        ]
        read_only_fields = ['is_active', 'created_at']

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                'Price must be greater than 0'
            )
        return value
    def validate_category_id(self, value):
        if not Category.objects.filter(id=value).exists():
            raise serializers.ValidationError('Bu id li categoriya mavjud emas')
        return value