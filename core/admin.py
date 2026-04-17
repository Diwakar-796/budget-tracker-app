from django.contrib import admin
from core.models import Transaction, Account, Category, Budget, Feedback

# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_editable = ['type', 'is_default']
    list_display = ['title', 'user', 'type', 'is_default']

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'account', 'category', 'amount', 'created_at']

@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_editable = ['currency']
    list_display = ['title', 'user', 'currency', 'opening_balance']

@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ['title', 'user']

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['user', 'message']
