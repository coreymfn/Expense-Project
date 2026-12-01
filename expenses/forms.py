from django import forms
from .models import Category, Expense, Income, Budget

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']
    def clean_name(self):
        name = self.cleaned_data['name']

        if Category.objects.filter(
            user=self.instance.user,
            name__iexact=name
        ).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError(
                "You already have a category with this name."
            )

        return name
    
class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['category', 'title', 'amount', 'description', 'date']

    def clean_amount(self):
        amount = self.cleaned_data['amount']

        if amount <= 0:
            raise forms.ValidationError("Amount must be greater than zero.")

        return amount

class IncomeForm(forms.ModelForm):
    class Meta:
        model = Income
        fields = ['source', 'amount', 'description', 'date']

    def clean_amount(self):
        amount = self.cleaned_data['amount']

        if amount <= 0:
            raise forms.ValidationError("Income amount must be greater than zero.")

        return amount

class BudgetForm(forms.ModelForm):
    class Meta:
        model = Budget
        fields = ['category', 'name', 'amount', 'start_date', 'end_date']
    def clean_amount(self):
        amount = self.cleaned_data['amount']

        if amount <= 0:
            raise forms.ValidationError("Budget amount must be greater than zero.")

        return amount
    def clean(self):
        cleaned_data = super().clean()

        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if start_date and end_date and end_date <= start_date:
            raise forms.ValidationError(
                "End date must be after the start date."
            )

        return cleaned_data