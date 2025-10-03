"""
URL configuration for ExpenseManager project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # category
    path("category/add/",views.CategoryCreateView.as_view(),name="category-add"),
    path("category/<int:pk>/change/",views.CategoryEditView.as_view(),name="category-edit"),
    path("category/<int:pk>/remove/",views.CategoryDeleteView.as_view(),name="category-delete"),
    # transactions
    path("transaction/add/",views.TransactionCreateView.as_view(),name="transaction-add"),
    path("transactions/<int:pk>/change/",views.TransactionUpdateView.as_view(),name="transaction-change"),
    path("transactions/<int:pk>/remove/",views.TransactionDeleteView.as_view(),name="transaction-delete"),
    path("transactions/summary/",views.TransactionSummaryView.as_view(),name="transactions-summary"),
    # expense summery
    path("expense/summary/",views.ExpenseSummeryView.as_view(),name="summary"),
    # chart
    path("chart/",views.ChartView.as_view(),name="song-chart"),
    #register
    path("register/",views.SignUpView.as_view(),name="signup"),
    #login
    path("",views.SignInView.as_view(),name="signin"),
    # logout
    path("signout/",views.SignOutView.as_view(),name="signout")
   



] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
