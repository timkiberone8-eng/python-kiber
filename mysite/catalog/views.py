from django.shortcuts import render

from .models import Product


def home(request):
    # При одинаковой цене первым идёт товар с меньшим id.
    products = Product.objects.order_by('price', 'id')
    return render(request, 'products_list.html', {
        'products': products,
    })
