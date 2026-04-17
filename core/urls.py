from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),

    path('transaction/<int:id>/', views.transaction_detail, name='transaction_detail'),
    path('transaction/add-transaction/', views.add_transaction, name='add_transaction'),
    path('transaction/edit-transaction/<int:id>/', views.edit_transaction, name='edit_transaction'),
    path('transaction/del-transaction/<int:id>/', views.del_transaction, name='del_transaction'),

    path('account/<int:id>/', views.account_view, name='account'),
    path('account/add-account/', views.add_account, name='add_account'),
    path('account/edit-account/<int:id>/', views.edit_account, name='edit_account'),
    path('account/del-account/<int:id>', views.del_account, name='del_account'),

    path('add-category/', views.add_category, name='add_category'),

    path('about/', views.about, name='about'),
    path('feedback/', views.feedback, name='feedback'),
]