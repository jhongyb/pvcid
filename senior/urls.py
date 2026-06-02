from django.urls import path
from . import views

urlpatterns=[
    path('',views.home, name='home'),
    path('senior/',views.senior, name='senior'),
    path('seniorlist/',views.seniorlist, name='seniorlist'),
    path('seniorid/', views.newsenior, name='newsenior'),
    path('seniorfylter/', views.seniorfylter, name='seniorfylter'),
    path('seniordelete/<pk>', views.seniordelete, name='seniordelete'),
    path('seniorupdate/<pk>', views.seniorupdate, name='seniorupdate'),
    path('seniorcamera/<pk>', views.seniorcamera, name='seniorcamera'),
    path('viewseniorid/<pk>', views.viewseniorid, name='viewseniorid'),
    path('viewseniora4/<pk>', views.viewseniora4, name='viewseniora4'),
    path('save-image/', views.save_image, name='save_image'),
]