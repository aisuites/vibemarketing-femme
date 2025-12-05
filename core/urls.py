from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('base-femme/nova/', views.base_femme_form, name='base_femme_new'),
    path('base-femme/<int:pk>/editar/', views.base_femme_form, name='base_femme_edit'),
]
