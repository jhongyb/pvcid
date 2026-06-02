from django.urls import path
from . import views

urlpatterns=[
    path('',views.regular_home,name='regular_home'),
    path('regular/new',views.regular_new,name='regular_new'),
    path('regular/list',views.regular_list,name='regular_list'),
    path('regular/<pk>regulara4',views.regular_a4,name='regular_a4'),
    path('regular/<pk>/regulararta',views.regular_arta,name='regular_arta'),
    path('regular/<pk>regularupdate',views.regular_update,name='regular_update'),
    path('regular/idlist',views.regular_idlist,name='regular_idlist'),
]