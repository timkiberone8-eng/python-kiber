from django.db import models


class Store(models.Model):
    # Магазин заводим один раз, даже если у него сотни товаров.
    name = models.CharField("Название", max_length=100)
    url = models.URLField("Сайт")

    def __str__(self):
        # Это имя увидим в списке магазинов при добавлении цены.
        return self.name


class PriceHistory(models.Model):
    # Ссылаемся на готовую модель из catalog. Второй класс Product не нужен.
    # PROTECT не даст удалить товар или магазин, пока на него ссылается история.
    product = models.ForeignKey("catalog.Product", on_delete=models.PROTECT)
    store = models.ForeignKey(Store, on_delete=models.PROTECT)
    # Две цифры после запятой оставляем для копеек.
    price = models.DecimalField("Цена", max_digits=8, decimal_places=2)
    # День выбираем сами, чтобы можно было добавить и вчерашнюю цену.
    date = models.DateField("Дата")

    def __str__(self):
        return f"{self.product} · {self.store} · {self.price} ₽ · {self.date}"
