from django.urls import path

from product.views import ProductListCreateView, ProductDetailView, CategoryListCreateView

urlpatterns = [
    path('categories/',CategoryListCreateView.as_view(),name='categories_list'),
    path('product/', ProductListCreateView.as_view(),name='product'),
    path('product/<int:pk>/', ProductDetailView.as_view(),name='product'),
]