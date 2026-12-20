from django.db import models


class Store(models.Model):
    # Магазин заводим один раз, даже если у него сотни товаров.
    name = models.CharField("Название", max_length=100)
    url = models.URLField("Сайт")

    def __str__(self):
        # Это имя увидим в списке магазинов при добавлении цены.
        return self.name
