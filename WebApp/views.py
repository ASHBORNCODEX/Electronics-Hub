from django.shortcuts import render, redirect
from Admin_App.models import ProductDB, CategoryDB
from WebApp.models import RegistrationDB, CartDB, ContactDB, OrderDB
from WebApp.decorators import session_login_redirect
from django.contrib import messages
from .models import NewsletterSubscriber
import razorpay


# Create your views here.
def home(request):
    product = ProductDB.objects.all().order_by('-id')[:4]
    cart_total = 0
    user_name = request.session.get('Name')  # user_name a variable
    if user_name:  # Session name below in Name
        cart_total = CartDB.objects.filter(UserName=user_name).count
    category = CategoryDB.objects.all()
    return render(request, 'HomePage.html', {'cart_total': cart_total, 'product': product, 'category': category})


def all_product(request):
    cart_total = 0
    user_name = request.session.get('Name')  # user_name a variable
    if user_name:  # Session name below in Name
        cart_total = CartDB.objects.filter(UserName=user_name).count
    product = ProductDB.objects.order_by('-id')[:4]
    return render(request, 'AllProducts.html', {'product': product, 'cart_total': cart_total})


def single_product(request, Product_ID):
    cart_total = 0
    recent_products = ProductDB.objects.all().order_by('?')[:3]
    category = CategoryDB.objects.all()
    user_name = request.session.get('Name')  # user_name a variable
    if user_name:  # Session name below in Name
        cart_total = CartDB.objects.filter(UserName=user_name).count
    product = ProductDB.objects.get(id=Product_ID)
    return render(request, 'SingleProduct.html', {'product': product, 'cart_total': cart_total, 'category': category,
                                                  'recent_products': recent_products})


def all_category(request):
    cart_total = 0
    user_name = request.session.get('Name')  # user_name a variable
    if user_name:  # Session name below in Name
        cart_total = CartDB.objects.filter(UserName=user_name).count
    category = CategoryDB.objects.all()
    return render(request, 'AllCategory.html', {'category': category, 'cart_total': cart_total})


def filtered_product(request, ctg_name):
    product = ProductDB.objects.filter(Category_Name=ctg_name)
    category = CategoryDB.objects.filter(Category_Name=ctg_name)
    return render(request, 'FilteredProducts.html', {'category': category, 'product': product})


# ******************************************************

def sign_in(request):
    return render(request, 'SignIn.html')


def sign_up(request):
    return render(request, 'SignUp.html')


def save_user_reg(request):
    if request.method == "POST":
        u_name = request.POST.get('username')
        email = request.POST.get('email')
        pwd = request.POST.get('password')
        c_pwd = request.POST.get('c_password')
        obj = RegistrationDB(UserName=u_name, Password=pwd, C_Password=c_pwd, E_Mail=email)
        obj.save()
        return redirect(sign_in)


def user_login(request):
    if request.method == "POST":
        u_name = request.POST.get('username')
        pwd = request.POST.get('password')
        if RegistrationDB.objects.filter(UserName=u_name, Password=pwd).exists():
            request.session['Name'] = u_name
            request.session['Password'] = pwd
            return redirect(home)
        else:
            return redirect(sign_up)
    else:
        return redirect(sign_up)


def user_logout(request):
    del request.session['Name']
    del request.session['Password']
    return redirect(home)


def cart_page(request):
    data = ProductDB.objects.all()
    recent_products = ProductDB.objects.all().order_by('?')[:3]
    product = CartDB.objects.filter(UserName=request.session['Name'])
    cart_total = 0
    user_name = request.session.get('Name')  # user_name a variable
    if user_name:  # Session name below in Name
        cart_total = CartDB.objects.filter(UserName=user_name).count()

        # Total Amount Calculation
        sub_total = 0
        delivery_charge = 0
        total_amount = 0
        product = CartDB.objects.filter(UserName=request.session['Name'])
        for i in product:
            sub_total += i.TotalPrice
            if sub_total > 500:
                delivery_charge = 50
            else:
                delivery_charge = 100
            total_amount = sub_total + delivery_charge
    return render(request, 'Cart.html',
                  {'data': data, 'product': product, 'sub_total': sub_total, 'cart_total': cart_total,
                   'delivery_charge': delivery_charge, 'total_amount': total_amount,
                   'recent_products': recent_products})


def save_to_cart(request):
    if request.method == "POST":
        username = request.POST.get("username")
        product_name = request.POST.get("product_name")

        # Safely get qty, default to 1
        try:
            qty = int(request.POST.get("qty", 1))
        except (TypeError, ValueError):
            qty = 1

        # Safely get price from POST, fallback to product price
        product = ProductDB.objects.filter(Product_Name=product_name).first()
        if product:
            price = product.Product_Price or 0
        else:
            price = 0

        # Total price calculation
        total = qty * price

        # Check if item already in cart
        existing_cart_item = CartDB.objects.filter(UserName=username, ProductName=product_name).first()
        if existing_cart_item:
            existing_cart_item.Quantity += qty
            existing_cart_item.TotalPrice = existing_cart_item.Quantity * existing_cart_item.Price
            existing_cart_item.save()
        else:
            img = product.Product_Image if product else None
            obj = CartDB(
                UserName=username,
                ProductName=product_name,
                Quantity=qty,
                Price=price,
                TotalPrice=total,
                Product_Image=img
            )
            obj.save()

    return redirect(cart_page)


@session_login_redirect
def update_cart_item(request, Item_ID):
    if request.method == "POST":
        qty = request.POST.get('action')
        try:
            cart_item = CartDB.objects.get(id=Item_ID)
            if qty == "increase":
                cart_item.Quantity += 1
            elif qty == "decrease":
                if cart_item.Quantity > 1:
                    cart_item.Quantity -= 1
                else:
                    cart_item.delete()  # remove from cart if quantity is zero
                    return redirect(cart_page)

            cart_item.TotalPrice = cart_item.Quantity * cart_item.Price
            cart_item.save()
        except  CartDB.DoesNotExist:
            pass
    return redirect(cart_page)


def cart_item_delete(request, Item_ID):
    data = CartDB.objects.filter(id=Item_ID)
    data.delete()
    return redirect(cart_page)


# ********************************

def contact_page(request):
    cart_total = 0
    user_name = request.session.get('Name')  # user_name a variable
    if user_name:  # Session name below in Name
        cart_total = CartDB.objects.filter(UserName=user_name).count
    return render(request, 'ContactUs.html', {'cart_total': cart_total})


def save_contact_page(request):
    if request.method == "POST":
        n = request.POST.get('name')
        e = request.POST.get('email')
        s = request.POST.get('subject')
        m = request.POST.get('message')
        obj = ContactDB(Name=n, E_Mail=e, Subject=s, Message=m)
        obj.save()
        return redirect(contact_page)


def check_out_page(request):
    user_name = request.session.get('Name')
    if not user_name:
        # Redirect or handle case when user is not logged in
        # For example: return redirect('login')
        return render(request, 'CheckOut.html', {'categories': CategoryDB.objects.all(),
                                                 'product': [], 'delivery_charge': 0, 'total_amount': 0, 'sub_total': 0,
                                                 })

    products = CartDB.objects.filter(UserName=user_name)
    categories = CategoryDB.objects.all()

    cart_total = products.count()  # Note: count() is a method, so call it

    sub_total = 0
    for item in products:
        sub_total += item.TotalPrice

    # Delivery charge logic: if subtotal > 500 then 50 else 100
    delivery_charge = 50 if sub_total > 500 else 100

    total_amount = sub_total + delivery_charge

    context = {
        'categories': categories,
        'product': products,
        'delivery_charge': delivery_charge,
        'total_amount': total_amount,
        'sub_total': sub_total,
    }
    return render(request, 'CheckOut.html', context)


def save_check_out(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        number = request.POST.get('number')
        address = request.POST.get('address')
        city = request.POST.get('city')
        pin = request.POST.get('pin')
        country = request.POST.get('country')
        total_price = request.POST.get('total_price')
        obj = OrderDB(Name=name, Email=email, Mobile_Number=number, Address=address, Place=city, PIN_CODE=pin,
                      Country=country,
                      TotalPrice=total_price)
        obj.save()
        return redirect(payment_page)


def payment_page(request):
    cart_total = 0
    user_name = request.session.get('Name')
    if user_name:
        cart_total = CartDB.objects.filter(UserName=user_name).count

        customer = OrderDB.objects.order_by('-id').first()

        payy = customer.TotalPrice
        amount = int(payy * 1000)
        pay_str = str(amount)

        if request.POST == "POST":
            order_currency = 'INR'
            client = razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT', 'VjHNO5zKeKxz8PYe7VnzwxMR'))
            payment = client.order.create({'amount': amount, 'currency': order_currency})

    categories = CategoryDB.objects.all()
    return render(request, 'PaymentPage.html', {'cart_total': cart_total, 'categories': categories,
                                            'pay_str': pay_str})


def subscribe_newsletter(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:
            # Save the email to database
            subscriber, created = NewsletterSubscriber.objects.get_or_create(email=email)
            if created:
                messages.success(request, "Subscribed successfully!")
            else:
                messages.info(request, "You are already subscribed.")
        else:
            messages.error(request, "Please enter a valid email.")
    return redirect(request.META.get('HTTP_REFERER', '/'))
