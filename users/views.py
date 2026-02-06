from django.shortcuts import render, redirect
from django.utils import timezone
from django.views import View
from django.contrib.auth import authenticate, login, logout
from .models import *
from .utls import generate_code
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string


class RegisterView(View):
    def get(self, request):
        return render(request, 'auth/register.html')

    def post(self,request):
        username = request.POST['username']
        phone = request.POST['phone']
        email = request.POST['email']
        image = request.FILES['image']
        address = request.POST['address']
        age = request.POST['age']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if User.objects.filter(username=username).exists():
            return render(request, 'auth/register.html', {
                "error": "Bu username band"
            })
        if User.objects.filter(email=email).exists():
            return render(request, 'auth/register.html', {
                "error": "Bu email allaqachon ro'yxatdan o'tgan"
            })

        if password !=confirm_password:
            return render(request, 'auth/register.html', {
                "error": "Parollar mos emas "
            })

        user = User.objects.create_user(
            username = username,
            email = email,
            phone = phone,
            image = image,
            address = address,
            age= age,
            password=password,
            is_active = False
        )

        code = generate_code()

        EmailCode.objects.create(
            user=user,
            code=code
        )

        subject = "Email tasdiqlash kodi"
        from_email = settings.EMAIL_HOST_USER
        to = [email]

        html_content = render_to_string(
            "auth/email_code.html",
            {"code": code, "username": username}
        )

        msg = EmailMultiAlternatives(
            subject=subject,
            body=f"Sizning tasdiqlash kodingiz: {code}",
            from_email=from_email,
            to=to

        )
        EmailCode.objects.create(user=user, code=code)

        request.session['user_id'] = user.id

        msg.attach_alternative(html_content, "text/html")
        try:
            msg.send()
        except Exception as e:
            # email ketmasa user yaratilib qolmasin desangiz:
            user.delete()
            return render(request, 'auth/register.html', {
                "error": f"Email yuborilmadi. Sabab: {e}"
            })
        return redirect('verify_email')


class Verify_EmailView(View):
    def get(self,request):
        return render(request, 'auth/verify_email.html')

    def post(self,request):
        code = request.POST['code']

        user_id = request.session.get('user_id')
        email_code = EmailCode.objects.filter(user_id=user_id, code=code, is_activated=False).last()

        if email_code is None or email_code.code != code:
            return render(request, 'auth/verify_email.html', {
                "error": "Kiritilgan Code Noto'g'ri"
            })
        time = timezone.now()
        if time > email_code.expires_at:
            return render(request, 'auth/verify_email.html', {
                "error": "Yaroqli muddati o'tgan"
            })

        email_code.is_activated = True
        email_code.save()

        user = User.objects.get(id=user_id)

        user.is_active = True
        user.save()
        return redirect('login')


class LoginView(View):
    def get(self, request):
        return render(request, 'auth/login.html')

    def post(self, request):
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request,  username=username, password=password)

        if user is None:
            return render(request, 'auth/login.html', {
                "error": "Login yoki Parol Noto'g'ri"
            })
        login(request,user)
        return redirect('home')

def logout1(request):
    logout(request)
    return redirect('login')

def add_to_cart(request,  id):
    product = Product.objects.get(id=id)

    quantity = int(request.POST.get("quantity", 1))
    cart_item = Cart.objects.filter(user=request.user, product=product).first()
    if cart_item:
        cart_item.quantity += int(quantity)
        cart_item.save()
    else:
        Cart.objects.create(
            user=request.user,
            product=product,
            quantity=quantity
        )

    return redirect('home')

def checkout(request):
    cart_items = Cart.objects.filter(user=request.user)
    if not cart_items:
        return redirect('home')

    total_price = sum(item.total_price for item in cart_items)

    if request.user.balance < total_price:
        return redirect('home')

    order = Order.objects.create(
        user=request.user
    )
    for item in cart_items:
        OrderItem.objects.create(
            product=item.product,
            order = order,
            quantity=item.quantity,
            price=item.product.price
        )


    cart_items.delete()
    return redirect('home')




