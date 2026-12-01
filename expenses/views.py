from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Category, Expense, Income, Budget
from .forms import CategoryForm, ExpenseForm, IncomeForm, BudgetForm
from django.db.models import Sum
# Create your views here.


@login_required
def category_list(request):
    categories = Category.objects.filter(user=request.user)

    return render(request, 'expenses/category_list.html', {
        'categories': categories
    })


@login_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user
            category.save()
            return redirect('category_list')
    else:
        form = CategoryForm()

    return render(request, 'expenses/category_form.html', {
        'form': form
    })
@login_required
def expense_list(request):
    expenses = Expense.objects.filter(user=request.user).order_by('-date')

    return render(request, 'expenses/expense_list.html', {
        'expenses': expenses
    })

@login_required
def expense_create(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)

        form.fields['category'].queryset = Category.objects.filter(
            user=request.user
        )

        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm()
        form.fields['category'].queryset = Category.objects.filter(
            user=request.user
        )

    return render(request, 'expenses/expense_form.html', {
        'form': form
    })
@login_required
def expense_edit(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)

    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)

        form.fields['category'].queryset = Category.objects.filter(
            user=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense)
        form.fields['category'].queryset = Category.objects.filter(
            user=request.user
        )

    return render(request, 'expenses/expense_form.html', {
        'form': form
    })
@login_required
def expense_delete(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)

    if request.method == 'POST':
        expense.delete()
        return redirect('expense_list')

    return render(request, 'expenses/expense_confirm_delete.html', {
        'expense': expense
    })
@login_required
def income_list(request):
    incomes = Income.objects.filter(user=request.user).order_by('-date')

    return render(request, 'expenses/income_list.html', {
        'incomes': incomes
    })
@login_required
def income_create(request):
    if request.method == 'POST':
        form = IncomeForm(request.POST)

        if form.is_valid():
            income = form.save(commit=False)
            income.user = request.user
            income.save()
            return redirect('income_list')
    else:
        form = IncomeForm()

    return render(request, 'expenses/income_form.html', {
        'form': form
    })
@login_required
def income_edit(request, pk):
    income = get_object_or_404(Income, pk=pk, user=request.user)

    if request.method == 'POST':
        form = IncomeForm(request.POST, instance=income)

        if form.is_valid():
            form.save()
            return redirect('income_list')
    else:
        form = IncomeForm(instance=income)

    return render(request, 'expenses/income_form.html', {
        'form': form
    })
@login_required
def income_delete(request, pk):
    income = get_object_or_404(Income, pk=pk, user=request.user)

    if request.method == 'POST':
        income.delete()
        return redirect('income_list')

    return render(request, 'expenses/income_confirm_delete.html', {
        'income': income
    })
@login_required
def budget_list(request):
    budgets = Budget.objects.filter(user=request.user).order_by('-start_date')

    return render(request, 'expenses/budget_list.html', {
        'budgets': budgets
    })
@login_required
def budget_create(request):
    if request.method == 'POST':
        form = BudgetForm(request.POST)

        form.fields['category'].queryset = Category.objects.filter(
            user=request.user
        )

        if form.is_valid():
            budget = form.save(commit=False)
            budget.user = request.user
            budget.save()
            return redirect('budget_list')
    else:
        form = BudgetForm()
        form.fields['category'].queryset = Category.objects.filter(
            user=request.user
        )

    return render(request, 'expenses/budget_form.html', {
        'form': form
    })
@login_required
def budget_edit(request, pk):
    budget = get_object_or_404(Budget, pk=pk, user=request.user)

    if request.method == 'POST':
        form = BudgetForm(request.POST, instance=budget)

        form.fields['category'].queryset = Category.objects.filter(
            user=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('budget_list')
    else:
        form = BudgetForm(instance=budget)
        form.fields['category'].queryset = Category.objects.filter(
            user=request.user
        )

    return render(request, 'expenses/budget_form.html', {
        'form': form
    })
@login_required
def budget_delete(request, pk):
    budget = get_object_or_404(Budget, pk=pk, user=request.user)

    if request.method == 'POST':
        budget.delete()
        return redirect('budget_list')

    return render(request, 'expenses/budget_confirm_delete.html', {
        'budget': budget
    })
@login_required
def dashboard(request):
    total_income = Income.objects.filter(
        user=request.user
    ).aggregate(total=Sum('amount'))['total'] or 0

    total_expenses = Expense.objects.filter(
        user=request.user
    ).aggregate(total=Sum('amount'))['total'] or 0

    remaining_balance = total_income - total_expenses

    return render(request, 'expenses/dashboard.html', {
        'total_income': total_income,
        'total_expenses': total_expenses,
        'remaining_balance': remaining_balance,
    })