import django_filters
from .models import Product

class ProductFilter(django_filters.FilterSet):
    min_val = django_filters.NumberFilter(
        field_name='price',
        lookup_expr='gte'
    )

    max_val = django_filters.NumberFilter(
        field_name='price',
        lookup_expr='lte',
    )
    category = django_filters.NumberFilter(
        field_name='category__id',
    )
    class Meta:
        model = Product
        fields = ['min_val','max_val','category']