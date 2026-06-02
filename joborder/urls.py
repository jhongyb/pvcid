from django.urls import path
from . import views

urlpatterns=[
    path('',views.jo_home,name='jo_home'),
    path('jo/new',views.jonew,name='jonew'),
    path('jo/list',views.jolist,name='jolist'),
    path('jo/<pk>joa4',views.joa4,name='joa4'),
    path('jo/<pk>/joarta',views.joarta,name='joarta'),
    path('jo/<pk>joupdate',views.joupdate,name='joupdate'),
    path('jo/idlist',views.jo_idlist,name='joidlist'),
]