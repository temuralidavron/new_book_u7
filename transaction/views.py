from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect

from account.models import CustomUser
from transaction.forms import TransactionForm


# Create your views here.

def create_transaction(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            from_user = form.cleaned_data.get('from_user')
            to_user = form.cleaned_data.get('to_user')
            amount = form.cleaned_data.get('amount')
            from_u=CustomUser.objects.get(username=from_user)
            to_u=CustomUser.objects.get(username=to_user)
            balance=from_u.balance
            if balance<amount:
                return HttpResponseForbidden("Siz juda ko'p so'rov yubordingiz. Iltimos, biroz kuting.")
            from_u.balance=balance-amount
            from_u.save()
            to_u.balance=balance+amount
            to_u.save()
            form.save()
            return redirect('book:list-book')
    form=TransactionForm()
    return render(request,'transaction/transaction.html',{'form':form})