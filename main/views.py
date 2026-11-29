from django.db.models import Sum
from django.shortcuts import render, redirect
from . import forms
from .models import Expense
import datetime

def index(request):
    if request.method == 'POST':
        expense = forms.ExpenseForm(request.POST)
        if expense.is_valid():
            expense.save()
    # GET REQUEST
    expenses = Expense.objects.all()
    total_expenses = expenses.aggregate(Sum('amount'))['amount__sum']
    expense_form = forms.ExpenseForm()

    # LOGIC TO CALCULATE 365 DAYS EXPENSES
    last_year = datetime.date.today() - datetime.timedelta(days=365)
    data = Expense.objects.filter(date__gt=last_year)
    yearly_sum = data.aggregate(Sum('amount'))['amount__sum']

    # MONTHLY sum
    last_month = datetime.date.today() - datetime.timedelta(days=30)
    data = Expense.objects.filter(date__gt=last_month)
    monthly_sum = data.aggregate(Sum('amount'))['amount__sum']

    #weekly sum
    last_week = datetime.date.today() - datetime.timedelta(days=7)
    data = Expense.objects.filter(date__gt=last_week)
    weekly_sum = data.aggregate(Sum('amount'))['amount__sum']

    # daily sum
    daily_sum = Expense.objects.filter().values('date').order_by('date').annotate(sum=Sum('amount'))

    # sums per category
    categorical_sums = Expense.objects.filter().values('category').annotate(sum=Sum('amount'))

    return render(request,'main/index.html', {'expense_form': expense_form, 'expenses': expenses, 'total_expenses': total_expenses, 'yearly_sum': yearly_sum, 'monthly_sum': monthly_sum, 'weekly_sum': weekly_sum, 'daily_sum': daily_sum, 'categorical_sums': categorical_sums})


def edit(request,id):
    expense = Expense.objects.get(id=id)
    expense_form = forms.ExpenseForm(instance=expense)
    if request.method == 'POST':
        form = forms.ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('/')
    return render(request,'main/edit.html',{'expense_form': expense_form})


def delete(request,id):
    if request.method == 'POST':
        expense = Expense.objects.get(id=id)
        expense.delete()
    return redirect('/')