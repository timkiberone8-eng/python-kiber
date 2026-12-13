from django.shortcuts import render

from .models import Product


def home(request):
    # При одинаковой цене первым идёт товар с меньшим id.
    products = Product.objects.order_by('price', 'id')
    # В адресе /?max_price=100 число приходит как строка '100'.
    max_price = request.GET.get('max_price', '').strip()
    error = ''
    if max_price:
        # Проверяем до int(), ведь адрес можно изменить вручную.
        if max_price.isdecimal() and len(max_price) <= 6:
            budget = int(max_price)
            # Два подчёркивания отделяют поле от условия «меньше или равно».
            # filter возвращает новую выборку. Сохраняем её в products.
            products = products.filter(price__lte=budget)
        else:
            error = 'Введите целое число от 0 до 999999. Пока показаны все товары.'
            max_price = ''

    return render(request, 'products_list.html', {
        'products': products,
        'max_price': max_price,
        'error': error,
    })
