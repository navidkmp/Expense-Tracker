import datetime
from django.db.models import Sum
from django.shortcuts import render, redirect, get_object_or_404
from . import forms
from .models import Expense


def get_key(request):
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key


def index(request):
    key = get_key(request)

    if request.method == 'POST':
        form = forms.ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.session_key = key
            expense.save()
        return redirect('/')

    mine = Expense.objects.filter(session_key=key)
    today = datetime.date.today()

    total_expenses = mine.aggregate(Sum('amount'))['amount__sum']
    yearly_sum = mine.filter(date__gt=today - datetime.timedelta(days=365)).aggregate(Sum('amount'))['amount__sum']
    monthly_sum = mine.filter(date__gt=today - datetime.timedelta(days=30)).aggregate(Sum('amount'))['amount__sum']
    weekly_sum = mine.filter(date__gt=today - datetime.timedelta(days=7)).aggregate(Sum('amount'))['amount__sum']
    daily_sum = mine.values('date').order_by('date').annotate(sum=Sum('amount'))
    categorical_sums = mine.values('category').annotate(sum=Sum('amount'))

    return render(request, 'main/index.html', {
        'expense_form': forms.ExpenseForm(),
        'expenses': mine,
        'total_expenses': total_expenses,
        'yearly_sum': yearly_sum,
        'monthly_sum': monthly_sum,
        'weekly_sum': weekly_sum,
        'daily_sum': daily_sum,
        'categorical_sums': categorical_sums,
    })


def edit(request, id):
    key = get_key(request)
    expense = get_object_or_404(Expense, id=id, session_key=key)

    if request.method == 'POST':
        form = forms.ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = forms.ExpenseForm(instance=expense)

    return render(request, 'main/edit.html', {'expense_form': form})


def delete(request, id):
    key = get_key(request)
    if request.method == 'POST':
        get_object_or_404(Expense, id=id, session_key=key).delete()
    return redirect('/')