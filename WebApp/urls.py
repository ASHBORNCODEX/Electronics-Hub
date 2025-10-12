from django.urls import path
from WebApp import views

urlpatterns=[
    path('' , views.home,name="home"),
    path('all_product/' , views.all_product,name="all_product"),
    path('single_product/<int:Product_ID>/' , views.single_product,name="single_product"),
    path('all_category/' , views.all_category,name="all_category"),
    path('filtered_product/<str:ctg_name>/' , views.filtered_product,name="filtered_product"),


    path('sign_up/' , views.sign_up,name="sign_up"),
    path('sign_in/' , views.sign_in,name="sign_in"),
    path('save_user_reg/' , views.save_user_reg,name="save_user_reg"),
    path('user_login/' , views.user_login,name="user_login"),
    path('user_logout/' , views.user_logout,name="user_logout"),

    path('cart_page/' , views.cart_page,name="cart_page"),
    path('save_to_cart/' , views.save_to_cart,name="save_to_cart"),
    path('update_cart_item/<int:Item_ID>/' , views.update_cart_item,name="update_cart_item"),
    path('cart_item_delete/<int:Item_ID>/' , views.cart_item_delete,name="cart_item_delete"),

    path('contact_page/' , views.contact_page,name="contact_page"),
    path('save_contact_page/' , views.save_contact_page,name="save_contact_page"),

    path('check_out_page/',views.check_out_page,name="check_out_page"),
    path('save_check_out/',views.save_check_out,name="save_check_out"),

    path('payment_page/',views.payment_page,name="payment_page"),









    path('subscribe/', views.subscribe_newsletter, name='subscribe_newsletter'),
    path('cart_page/' , views.cart_page,name="cart_page"),

]