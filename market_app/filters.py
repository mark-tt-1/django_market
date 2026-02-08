import django_filters
from .models import Product

class ProductFilter(django_filters.FilterSet):
        
    price_min=django_filters.NumberFilter(field_name="price",lookup_expr="gte")
    price_max=django_filters.NumberFilter(field_name="price",lookup_expr="lte")

    is_in_stock = django_filters.BooleanFilter(field_name="in_stock")
    
    class Meta:
        model=Product
        fields=["owner","in_stock","price_min","price_max",]