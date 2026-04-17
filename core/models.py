from django.db import models
from auths.models import User
from django.utils import timezone

# Create your models here.

TYPE_CHOICES = (
    ('income', 'Income'),
    ('expense', 'Expense'),
)

CURRENCY_CHOICES = (
    ('INR', 'INR'),
    ('USD', 'USD'),
    ('EUR', 'EUR'),
    ('JPY', 'JPY'),
    ('BTC', 'BTC'), 
)

class Category(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=50)
    is_default = models.BooleanField(null=True, blank=True, default=False)
    type = models.CharField(max_length=7, choices=TYPE_CHOICES, default='expense')

    class Meta:
        unique_together = ('user', 'title')
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.title
    
class Account(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=50)
    currency = models.CharField(max_length=10, choices=CURRENCY_CHOICES, default='INR')
    opening_balance = models.DecimalField(max_digits=99, decimal_places=2, null=True, blank=True)

    class Meta:
        unique_together = ('user', 'title')

    def current_balance(self):
        income = 0
        expense = 0
        transactions = self.transaction_set.all()

        for txn in transactions:
            if txn.category.type == 'income':
                income += txn.amount
            elif txn.category.type == 'expense':
                expense += txn.amount

        return self.opening_balance + income - expense #, income, expense

    def __str__(self):
        return self.title
    
class Transaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    account = models.ForeignKey(Account, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    title = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=99, decimal_places=2)
    created_at = models.DateTimeField(default=timezone.now, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    
    def __str__(self):
        return self.title
    
class Budget(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=50)

    def __str__(self):
        return self.title
    
class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    message = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
    
