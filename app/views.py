from django.shortcuts import render, get_object_or_404
from .models import Product, Category, Customer, Order

def home(request):
    products = Product.objects.filter(availability=True)[:8]
    categories = Category.objects.filter(parent__isnull=True)
    return render(request, 'app/home.html', {
        'products': products,
        'categories': categories
    })

def product_list(request, category_id=None):
    if category_id:
        category = get_object_or_404(Category, id=category_id)
        products = Product.objects.filter(category=category, availability=True)
    else:
        category = None
        products = Product.objects.filter(availability=True)
    
    categories = Category.objects.filter(parent__isnull=True)
    return render(request, 'app/product_list.html', {
        'products': products,
        'category': category,
        'categories': categories
    })

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'app/product_detail.html', {'product': product})

def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'app/customer_list.html', {'customers': customers})

def order_list(request):
    orders = Order.objects.all().order_by('-order_date')
    return render(request, 'app/order_list.html', {'orders': orders})

def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'app/order_detail.html', {'order': order})