from django.db import models
from django.utils.text import slugify


class Phone(models.Model):

    name = models.CharField(
        max_length=50,
        default='',
        verbose_name="Наименование"
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Стоимость"
    )

    image = models.ImageField(
        upload_to='phones/',
        verbose_name="Изображение",
        blank=True,
        null=True
    )

    release_date = models.DateField(
        verbose_name="Дата выхода",
        blank=True,
        null=True
    )

    lte_exists = models.BooleanField(
        verbose_name="Наличие LTE",
        default=False
    )

    slug = models.SlugField(
        max_length=50,
        unique=True,
        blank=True
    )

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
