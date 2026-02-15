from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse

def product_list(request):
    # Manually created product data
    products = [
        {"name": "Laptop", "price": 75000, "category": "Electronics"},
        {"name": "Chair", "price": 2500, "category": "Furniture"},
        {"name": "Book", "price": 500, "category": "Stationery"},
        {"name": "Shoes", "price": 2000, "category": "Fashion"},
    ]

    # Return JSON response
    return JsonResponse(products, safe=False)
    


