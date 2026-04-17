from django.shortcuts import render, redirect
from core.models import Transaction, Account, Category, Feedback
from core.forms import TransactionForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from django.db.models import Q
from django.utils import timezone
from datetime import timedelta, datetime

# Create your views here.

def home(request):
    form = TransactionForm()

    total_income = 0
    total_expense = 0
    total_balance = 0
    transactions = []
    category_totals = {}
    category_labels = []
    category_values = []

    if request.user.is_authenticated:
        if request.method == 'GET':
            query = request.GET.get('query')
            if query:
                transactions = Transaction.objects.filter(user=request.user).filter(Q(title__icontains=query) | Q(category__title__icontains=query) | Q(description__icontains=query) | Q(account__title__icontains=query))
            else:    
                today = timezone.localtime().date()

                start_date = request.GET.get('start_date')
                end_date = request.GET.get('end_date')

                if start_date:
                    start = datetime.fromisoformat(start_date)
                else:
                    first_date = Transaction.objects.filter(user=request.user).order_by('created_at').values_list('created_at', flat=True).first()
                    start = first_date
                if end_date:
                    end = datetime.fromisoformat(end_date)
                else:
                    end = today

                transactions = Transaction.objects.filter(user=request.user, created_at__date__range=[start, end])

        for txn in transactions:
            if txn.category.type == 'expense':
                total_expense += txn.amount
                category_title = txn.category.title
                category_totals[category_title] = (category_totals.get(category_title, 0) + txn.amount)

            elif txn.category.type == 'income':
                total_income += txn.amount

        accounts = Account.objects.filter(user=request.user)
        for acc in accounts:
            total_balance += acc.opening_balance
        
        total_balance = float(total_balance + total_income - total_expense)
        total_income = float(total_income)
        total_expense = float(total_expense)
    
        for name, total in category_totals.items():
            category_labels.append(name)
            category_values.append(float(total))
    
    context = {
        'form': form,
        'total_income': total_income,
        'total_expense': total_expense,
        'total_balance': total_balance,
        'category_labels': category_labels,
        'category_totals': category_values,
        'transactions': transactions,
    }

    return render(request, 'core/home.html', context)

@login_required
def transaction_detail(request, id):
    transaction = Transaction.objects.get(user=request.user, id=id)
    form = TransactionForm(instance=transaction)

    if request.method == 'POST':
        form = TransactionForm(request.POST, instance=transaction)
        
    context = {
        'form': form,
        'transaction': transaction,
    }    
    return render(request, 'core/transaction_detail.html', context)

@login_required
def add_transaction(request):
    form = TransactionForm()
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            form.save()
            messages.success(request, 'Transaction added successfully!')
            return redirect('core:home')
        else:
            messages.error(request, 'Something went wrong!')
    return render(request, 'core/home.html', {'form':form})

@login_required
def edit_transaction(request, id):
    transaction = Transaction.objects.get(user=request.user, id=id)
    form = TransactionForm(instance=transaction)

    if request.method == 'POST':
        form = TransactionForm(request.POST, instance=transaction)
        if form.is_valid():
            form.save()
            messages.success(request, 'Transaction updated successfully!')
            return redirect('core:transaction_detail', id=id)
        else:
            messages.error(request, 'Something went wrong!')
    
    return render(request, 'core/transaction_detail.html', {'form': form})

@login_required
def del_transaction(request, id):
    if request.method == 'POST':
        transaction = Transaction.objects.get(user=request.user, id=id)
        transaction.delete()
        messages.success(request, 'Transaction deleted successfully!')
        return redirect('core:home')
    
@login_required
def account_view(request, id):
    form = TransactionForm()
    account = Account.objects.get(id=id, user=request.user)

    total_income = 0
    total_expense = 0
    category_totals = {}
    category_labels = []
    category_values = []
    daily_expenses = {}

    if request.method == 'GET':
        query = request.GET.get('query')
        if query:
            transactions = Transaction.objects.filter(user=request.user, account=account).filter(Q(title__icontains=query) | Q(category__title__icontains=query) | Q(description__icontains=query) | Q(account__title__icontains=query))
        else:
            today = timezone.localtime().date()

            start_date = request.GET.get('start_date')
            end_date = request.GET.get('end_date')

            if start_date:
                start = datetime.fromisoformat(start_date)
            else:
                first_date = Transaction.objects.filter(user=request.user).order_by('created_at').values_list('created_at', flat=True).first()
                start = first_date
            if end_date:
                end = datetime.fromisoformat(end_date)
            else:
                end = today

            transactions = Transaction.objects.filter(user=request.user, account=account, created_at__date__range=[start, end])

    for txn in transactions:
        if txn.category.type == 'expense':
            total_expense += txn.amount
            category_title = txn.category.title
            category_totals[category_title] = (category_totals.get(category_title, 0) + txn.amount)

            date_key = txn.created_at.date()
            daily_expenses[date_key] = daily_expenses.get(date_key, 0) + txn.amount

        elif txn.category.type == 'income':
            total_income += txn.amount

    total_balance = float(account.opening_balance + total_income - total_expense)
    total_income = float(total_income)
    total_expense = float(total_expense)

    for name, total in category_totals.items():
        category_labels.append(name)
        category_values.append(float(total))

    labels = []
    values = []

    for date, amount in sorted(daily_expenses.items()):
        labels.append(date.strftime('%d %b'))
        values.append(float(amount))

    messages.success(request, f"Account switch to {account.title}")
    
    context = {
        'form': form,
        'account': account,
        'total_income': total_income,
        'total_expense': total_expense,
        'total_balance': total_balance,
        'transactions': transactions,
        'category_labels': category_labels,
        'category_totals': category_values,

        'labels': labels,
        'values': values,
    }

    return render(request, 'core/account.html', context)
    
@login_required
def add_account(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            balance = request.POST.get('balance')
            if balance == None:
                balance = 0
            
            Account.objects.create(user=request.user, title=title, opening_balance=balance)
            messages.success(request, 'Account created successfully!')
        else:
            messages.error(request, 'Account title can not be empty.')
        return redirect('core:home')

@login_required
def edit_account(request, id):
    if request.method == 'POST':
        account = Account.objects.get(user=request.user, id=id)
        title = request.POST.get('title')
        if title:
            balance = request.POST.get('balance')
            if balance == None:
                balance = 0

            account.title = title
            account.opening_balance = balance
            account.save()
        else:
            messages.success(request, 'Account title can not be empty.')
        return redirect('core:home')

@login_required
def del_account(request, id):
    if request.method == 'POST':
        account = Account.objects.get(user=request.user, id=id)
        account_count = Account.objects.filter(user=request.user).count()
        if account_count <= 1:
            messages.error(request, 'You must have at least one account.')
            return redirect('core:home')
         
        account.delete()
        messages.success(request, "Account deleted successfully!")
        return redirect('core:home')
    
@login_required
def add_category(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        type = request.POST.get('type')
        if not type:
            type = "expense"
            
        if title:
            Category.objects.create(user=request.user, title=title, type=type)
            messages.success(request, 'Category created successfully!')
            return redirect('core:home')
        else:
            messages.error(request, 'Category title can not be empty.')
    return render(request, 'core/home.html')

def about(request):
    return render(request, 'core/about.html')

def feedback(request):
    if request.method == 'POST':
        message = request.POST.get('message')
        if message:
            Feedback.objects.create(
                user=request.user,
                message=message,
            )
            messages.success(request, 'Your feedback sent successfully!')
            return redirect('core:feedback')
        else:
            messages.error(request, 'Message can not be empty.')
        
    return render(request, 'core/feedback.html')