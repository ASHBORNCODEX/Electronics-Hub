from django.urls import path
from Admin_App import views

urlpatterns=[
    path('dashboard/',views.dashboard, name="dashboard" ),
    path('add_category/',views.add_category, name="add_category" ),
    path('save_category/',views.save_category, name="save_category" ),
    path('display_category/',views.display_category, name="display_category" ),
    path('edit_category/<int:Category_ID>/',views.edit_category, name="edit_category"),
    path('update_category/<int:Category_ID>/',views.update_category, name="update_category"),
    path('delete_category/<int:C_ID>/',views.delete_category, name="delete_category"),


    path('add_product/',views.add_product, name="add_product"),
    path('save_product/',views.save_product, name="save_product"),
    path('display_product/',views.display_product, name="display_product"),
    path('edit_product/<int:Product_ID>/',views.edit_product, name="edit_product"),
    path('update_product/<int:Product_ID>/',views.update_product, name="update_product"),
    path('delete_product/<int:P_ID>/',views.delete_product, name="delete_product"),

    path('admin_login_page/',views.admin_login_page, name="admin_login_page"),
    path('admin_login/',views.admin_login, name="admin_login"),
    path('admin_logout/',views.admin_logout, name="admin_logout"),


]