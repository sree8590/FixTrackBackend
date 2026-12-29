from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from dateutil.relativedelta import relativedelta



class Product(models.Model):

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='products'
    )

    product_name = models.CharField(max_length=150)
    brand = models.CharField(max_length=100)
    model_number = models.CharField(max_length=100)
    serial_number = models.CharField(max_length=100, unique=True)

    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product_name} - {self.serial_number}"

class Warranty(models.Model):
    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name='warranty'
    )
    purchase_date = models.DateField()
    warranty_duration_months = models.PositiveIntegerField()
    warranty_expiry_date = models.DateField(
        blank=True,
        null=True
    )
    purchase_invoice = models.ImageField(
        upload_to='warranty_invoices/',
        null=True,
        blank=True
    )

    def save(self, *args, **kwargs):
        if self.purchase_date and self.warranty_duration_months:
            self.warranty_expiry_date = (
                self.purchase_date +
                relativedelta(months=self.warranty_duration_months)
            )

        super().save(*args, **kwargs)

    @property
    def status(self):
        if self.warranty_expiry_date:
            if self.warranty_expiry_date >= timezone.localdate():
                return 'Active'
        return 'Expired'

    def __str__(self):
        return f"{self.product.product_name} - Warranty"
