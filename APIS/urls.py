
from django.urls import path
from produst import views

urlpatterns = [
    path('products/', views.product_list, name='product-list'),
   

]