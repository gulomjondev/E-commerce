from django.urls import path
from .views import RegisterView, LoginView, LogoutView, ProfileView, AddressListCreateView, AddressDetailView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/',    LoginView.as_view(),    name='login'),
    path('logout/',   LogoutView.as_view(),   name='logout'),
    path('profile/',  ProfileView.as_view(),  name='profile'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('address/',AddressListCreateView.as_view(),name='address_list_create'),
    path('address/<int:pk>',AddressDetailView.as_view(),name='address_detail'),

]