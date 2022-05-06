from django.contrib import admin
from .models import Contact, CustomUser, Balance, Transaction, Withdrawals, Address
# from .forms import CustomUserCreationForm
from django.contrib.auth.admin import UserAdmin
# Register your models here.

class CustomUserAdmin(UserAdmin):
  model = CustomUser
  # add_form = CustomUserCreationForm
admin.site.register(CustomUser, CustomUserAdmin)

class ContactAdmin(admin.ModelAdmin):
  list_display = ('name', 'email', 'message')

admin.site.register(Contact, ContactAdmin)

class BalanceAdmin(admin.ModelAdmin):
  list_display = ('user', 'username')

admin.site.register(Balance, BalanceAdmin)

class TransactionAdmin(admin.ModelAdmin):
  list_display = ('sn', 'user', 'user', 'amount')

admin.site.register(Transaction, TransactionAdmin)
class WithdrawalsAdmin(admin.ModelAdmin):
  list_display = ('username', 'amount')

admin.site.register(Withdrawals, WithdrawalsAdmin)

admin.site.register(Address)
