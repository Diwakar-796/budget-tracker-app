from core.models import Transaction, Account, Category, CURRENCY_CHOICES
from django.db.models import Q

def default(request):
    accounts = []
    categories = []
    transactions = []
    
    if request.user.is_authenticated:
        accounts = Account.objects.filter(user=request.user)
        categories = Category.objects.filter(Q(is_default=True, user=None) | Q(user=request.user))

    return {
        'accounts': accounts,
        'categories': categories,
        'currencies': CURRENCY_CHOICES,
    }