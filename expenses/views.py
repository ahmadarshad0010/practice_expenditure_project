from django.shortcuts import render
from django.views.generic import CreateView,TemplateView,ListView,UpdateView,DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from expenses.models import Expenses
from expenses.forms import ExpensesForm
from datetime import date
from django.db.models import Sum as modelsum


class Home(TemplateView):
    template_name = 'expenses/home.html'

class SignUp(CreateView):
    form_class = UserCreationForm
    template_name = 'expenses/sign.html'
    success_url = reverse_lazy('login')

class Login(LoginView):
    template_name = 'expenses/login.html'
    def get_success_url(self):
        return reverse_lazy ('list')

class CreateExpenseView(LoginRequiredMixin, CreateView):
    model = Expenses
    form_class = ExpensesForm
    template_name = 'expenses/add_expense.html'
    success_url = reverse_lazy('list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class ListExpenseView(LoginRequiredMixin, ListView):
    model = Expenses
    template_name = 'expenses/expense_list.html'
    context_object_name = 'expenses'

    def get_queryset(self):
        information = Expenses.objects.filter(user = self.request.user)

        category = self.request.GET.get('category')
        start_date = self.request.GET.get('start_date')
        end_date = self.request.GET.get('end_date')

        if category :
             information = information.filter(category = category)
        if start_date and end_date :
            information = information.filter(date__range = [start_date, end_date])
        
        return information
    
    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)

        today = date.today()
        month = today.month
        monthly_expense = Expenses.objects.filter(
            user = self.request.user,
            date__year = today.year,
            date__month = today.month
        ).aggregate(total = modelsum('amount'))

        context['monthly_expense'] = monthly_expense['total']
        context['month'] = month
        return context

class UpdateExpenseView(UpdateView):
    model = Expenses
    fields = ['amount','category','date']
    template_name = 'expenses/update_expense.html'
    success_url = reverse_lazy('list')

class DeleteExpenseView(DeleteView):
    model = Expenses
    template_name = 'expenses/delete_expense.html'
    success_url = reverse_lazy('list')