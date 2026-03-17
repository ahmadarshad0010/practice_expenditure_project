from django.urls import path
from expenses.views import (
    SignUp, 
    Login,
    CreateExpenseView,
    ListExpenseView,
    Home,
    UpdateExpenseView,
    DeleteExpenseView
)

urlpatterns = [
    path('',Home.as_view(),name = 'home'),
    path('signup/',SignUp.as_view(),name = 'signup'),
    path('login/',Login.as_view(),name = 'login'),
    path('add/',CreateExpenseView.as_view(),name = 'add'),
    path('list/',ListExpenseView.as_view(),name = 'list'),
    path('update/<int:pk>/',UpdateExpenseView.as_view(),name = 'update'),
    path('delete/<int:pk>/',DeleteExpenseView.as_view(),name = 'delete'),
]
