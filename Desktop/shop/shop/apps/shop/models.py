from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название бренда")
    description = models.TextField(verbose_name="Описание бренда")
    logo = models.ImageField(verbose_name="Логотип бренда")
    country = models.CharField(max_length=100, verbose_name="Страна", blank=True, default="")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Бренд"
        verbose_name_plural = "Бренды"


class Product(models.Model):
    CATEGORY_CHOICES = (
        ("men", "Мужская"),
        ("women", "Женская"),
        ("kids", "Детская"),
    )

    name = models.CharField(max_length=200, verbose_name="Название товара")
    description = models.TextField(verbose_name="Описание товара")
    price = models.FloatField(verbose_name="Цена")
    size = models.CharField(max_length=10, verbose_name="Размер")
    image = models.ImageField(verbose_name="Изображение товара")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name="Категория")
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name="products",
                              verbose_name="Бренд")
    in_stock = models.BooleanField(default=True, verbose_name="В наличии")

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"

    def __str__(self):
        return f"{self.name} - {self.price} сом, {self.category}"
