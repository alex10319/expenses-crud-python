from django.urls import path
from .views import (
    ExpenseListView,
    ExpenseDetailView,
    ExpenseSummaryView
)

urlpatterns = [
    path("", ExpenseListView.as_view()),
    path("<int:id>/", ExpenseDetailView.as_view()),
    path("summary/", ExpenseSummaryView.as_view()),
]
