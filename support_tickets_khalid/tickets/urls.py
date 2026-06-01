from django.urls import path
from . import views

urlpatterns = [
    path('', views.ticket_list, name='ticket_list'),
    path('ticket/<int:id>/', views.ticket_detail, name='ticket_detail'),
    path('ticket/create/', views.create_ticket, name='create_ticket'),
    path('ticket/<int:id>/edit/', views.edit_ticket, name='edit_ticket'),
    path('ticket/<int:id>/delete/', views.delete_ticket, name='delete_ticket'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
]