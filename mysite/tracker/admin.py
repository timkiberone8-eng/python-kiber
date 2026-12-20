from django.contrib import admin

from .models import PriceHistory, Store

# Product уже зарегистрирован в catalog/admin.py.
admin.site.register(Store)


@admin.register(PriceHistory)
class PriceHistoryAdmin(admin.ModelAdmin):
    # Сначала выбери товар и дату справа, затем сравни цены в магазинах.
    list_display = ("product", "store", "date", "price")
    list_filter = ("product", "date", "store")
    ordering = ("-date", "price")  # Сначала новые дни, внутри дня дешевле сверху.
