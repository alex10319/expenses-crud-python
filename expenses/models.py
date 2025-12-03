from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

class Expense(models.Model):
    """Modelo principal para los gatos"""
    class PaymentMethod(models.TextChoice):
        CASH = 'cash', 'Efectivo'
        CREDIT_CARD = 'credit_card', 'Tarjeta de Crédito'
        DEBIT_CARD = 'debit_card', 'Tarjeta de Débito'
        TRANSFER = 'transfer', 'Transferencia'
        OTHER = 'other', 'Otro'
    description = models.CharField(max_length=255)
    amount = models.ForeignKey(max_digit=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    category = models.CharField(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='expense')
    payment_method = models.CharField(choices=PaymentMethod.choices, default=PaymentMethod.CASH)
    date = models.DateField()    

    def __str__(self):
        return self.description

class Category(models.Model):
    """Categorias para clasificar los gastos"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    color = models.CharField(max_length=7, default='#3498db')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural="Categories"
        def __str__(self):
            return self.name