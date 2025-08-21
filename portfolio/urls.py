from django.urls import path
from . import views

urlpatterns = [
    path('', views.portfolio_list, name='portfolio_list'),             # /portfolio/
    path('create/', views.portfolio_create, name='portfolio_create'),  # /portfolio/create/
    path('<int:portfolio_id>/edit/', views.portfolio_edit, name='portfolio_edit'),
    path('<int:portfolio_id>/delete/', views.portfolio_delete, name='portfolio_delete'),
    path('register/', views.register, name='register'),
    path('about/', views.about_view, name='about'),
]
