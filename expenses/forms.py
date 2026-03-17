from django import forms
from expenses.models import Expenses

class ExpensesForm(forms.ModelForm):
    class Meta:
        model = Expenses 
        fields = ['amount','category','date']