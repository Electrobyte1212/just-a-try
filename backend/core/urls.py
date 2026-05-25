from django.urls import path
from . import views 
urlpatterns=[
    path('home/',views.home,name="home"),
    path('login/',views.userlogin,name="userlogin"),
    path('signup/',views.usersignup,name="usersignup"),
    path('logout/',views.userlogout,name="userlogout"),
    path('order/',views.order,name="order"),
    path('reservation/',views.reservation_view,name="reservation"),
    path('add_products/',views.add_products,name="add_products"),
    path('add_to_cart/',views.add_to_cart,name="add_to_cart"),
    
    path('cart/',views.cart,name="cart"),
]