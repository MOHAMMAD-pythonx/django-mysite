from django.urls import path , include
from . views import product_list
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('',views.product_list, name = 'product_list'),
    path('add_product/', views.add_product, name='add_product'),
    path('signup/', views.signup_view, name='signup'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('edit_product/<int:pk>/', views.edit_product, name='edit_product'),
    path('delete_product/<int:pk>/', views.delete_product, name='delete_product'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('update_tedad/<int:pk>/',views.update_tedad, name= 'update_tedad'),
    path('profile/', views.profile_view, name='profile'),
]