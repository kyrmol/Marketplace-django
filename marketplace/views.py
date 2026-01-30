from django.shortcuts import render, get_object_or_404
from django.db.models import Count, Sum, Q
from .models import Product, Category

# Homepage with search and filtering
def index(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    sort = request.GET.get('sort', '-created_at')
    search = request.GET.get('search', '')
    category = request.GET.get('category', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')

    # Search
    if search:
        products = products.filter(
            Q(title__icontains=search) | Q(description__icontains=search)
        )

    # Category filter
    if category:
        products = products.filter(category_id=category)

    # Price range filter
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    # Sorting
    products = products.order_by(sort)

    context = {
        'products': products,
        'categories': categories,
        'search': search,
        'category': category,
        'sort': sort,
        'min_price': min_price,
        'max_price': max_price,
    }
    return render(request, 'marketplace/index.html', context)

# Detail Page
def detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    related_products = Product.objects.filter(category=product.category).exclude(pk=pk)[:4]
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'marketplace/detail.html', context)

# Dashboard
def dashboard(request):
    products = Product.objects.all()
    total_products = products.count()
    total_value = products.aggregate(Sum('price'))['price__sum'] or 0
    avg_price = products.aggregate(avg_price=Sum('price') / Count('id'))['avg_price'] if total_products > 0 else 0
    total_categories = Category.objects.count()

    context = {
        'products': products,
        'total_products': total_products,
        'total_value': total_value,
        'avg_price': avg_price,
        'total_categories': total_categories,
    }
    return render(request, 'marketplace/dashboard.html', context)
