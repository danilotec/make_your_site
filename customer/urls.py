from django.urls import path
from . import views

app_name = 'customer'

urlpatterns = [
    path('', views.index , name='index'),
    path('<str:page_title>/<int:page_id>', views.page_view, name='page_view'),
    path('login/', views.login_view, name='login_view'),
    path('register/', views.register_view, name='register_view'),
    path('logout/', views.logout_view, name='logout_view'),
    path('create/', views.create_page, name='create_page'),
    path('edit/', views.edit_page, name='edit_page'),
]