from django.urls import path
from . import views
from .views import event_form

urlpatterns = [

    path('add/', views.add_event, name='add_event'),
    path('',views.event_list,name='event_list'),
    path('update/<int:id>/', views.update_event, name='update_event'),
    path('delete/<int:id>/', views.delete_event, name='delete_event'),
    path('form/',event_form),
]