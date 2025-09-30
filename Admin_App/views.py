from django.shortcuts import render , redirect
from Admin_App.models import CategoryDB , ProductDB
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from WebApp.views import home

# Create your views here.
def dashboard(request):
    return render(request , 'DashBoard.html')

def add_category(request):
    return render(request,'Add_Category.html')

def save_category(request):
    if request.method=="POST":
        cn = request.POST.get('c_name')
        cd = request.POST.get('c_description')
        i = request.FILES['c_image']
        obj = CategoryDB(Category_Name=cn,Category_Description=cd,Category_Image=i)
        obj.save()
        return redirect(add_category)

def display_category(request):
    category = CategoryDB.objects.all()
    return render(request, 'Display_Category.html', {'category' : category})

def edit_category(request,Category_ID):
    data = CategoryDB.objects.get(id=Category_ID)
    return render(request,'Edit_Category.html', {'data' : data})

def update_category(request,Category_ID):
    if request.method=="POST":
        cn = request.POST.get('c_name')
        cd = request.POST.get('c_description')
        try:
            i = request.FILES['c_image']
            fs = FileSystemStorage()
            file = fs.save(i.name, i)
        except MultiValueDictKeyError:
            file = CategoryDB.objects.get(id=Category_ID).Category_Image
        CategoryDB.objects.filter(id=Category_ID).update(Category_Name=cn, Category_Description=cd , Category_Image=file)
        return redirect(display_category)

def delete_category(request,C_ID):
    category = CategoryDB.objects.filter(id=C_ID)
    category.delete()
    return redirect(display_category)

# *********************************************** #

def add_product(request):
    category = CategoryDB.objects.all()
    return render(request, 'Add_Product.html', {'category' : category})

def save_product(request):
    if request.method=="POST":
        cn = request.POST.get('c_name')
        pn = request.POST.get('p_name')
        pd = request.POST.get('p_description')
        pp = request.POST.get('price')
        i = request.FILES['p_image']
        obj = ProductDB(Category_Name=cn,Product_Name=pn,Product_Description=pd,Product_Price=pp,Product_Image=i)
        obj.save()
        return redirect(add_product)

def display_product(request):
    product = ProductDB.objects.all()
    return render(request , 'Display_Product.html' , {'product' : product})

def edit_product(request,Product_ID):
    data = ProductDB.objects.get(id=Product_ID)
    category = CategoryDB.objects.all()
    return render(request , 'Edit_Product.html',{'data' : data , 'category' :category})

def update_product(request,Product_ID):
    if request.method=="POST":
        cn = request.POST.get('c_name')
        pn = request.POST.get('p_name')
        pd = request.POST.get('p_description')
        pp = request.POST.get('price')
        try :
            i = request.FILES['p_image']
            fs = FileSystemStorage()
            file = fs.save(i.name, i)
        except MultiValueDictKeyError:
            file = ProductDB.objects.get(id=Product_ID).Product_Image
        ProductDB.objects.filter(id=Product_ID).update(Category_Name=cn,Product_Name=pn,Product_Description=pd,Product_Price=pp,Product_Image=file)
        return redirect(display_product)

def delete_product(request,P_ID):
    product = ProductDB.objects.filter(id=P_ID)
    product.delete()
    return redirect(display_product)

# *********************************************** #

def admin_login_page(request):
    return render(request , 'Admin_Login.html')

def admin_login(request):
    if request.method=="POST":                                                              # AshBorn
        u_name=request.POST.get('username')                                                 # AshBorn@12345
        pwd =request.POST.get('password')
        if User.objects.filter(username__contains=u_name).exists():
            x = authenticate(username = u_name , password = pwd)
            if x is not None:
                login(request , x)
                request.session['username'] = u_name
                request.session['password'] = pwd
                return redirect(dashboard)
            else :
                return redirect(admin_login_page)
        else:
            return redirect(admin_login_page)

def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(home)