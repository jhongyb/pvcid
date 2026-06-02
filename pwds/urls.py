from django.urls import path
from . import views



urlpatterns=[
    path('pwd/',views.pwdhome,name='pwdhome'),
    path('pwd/newpwd/',views.pwdnew,name='pwdnew'),
    path('pwd/pwdlist/',views.pwdlist,name='pwdlist'),
    path('pwd/viewPwda4/<pk>',views.viewPwda4,name='viewPwda4'),
    path('pwd/pwddelete/<pk>',views.pwddelete,name='pwddelete'),
    path('pwd/pwdupdate/<pk>',views.pwdupdate,name='pwdupdate'),
    path('pwd/unified/<pk>',views.unified,name='unified')
]
