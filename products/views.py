from django.shortcuts import render
from django.views import View
from products.models import Category, Product


class HomeView(View):
    def get(self, request):
        categories = Category.objects.all().order_by('-id')[:4]
        products = Product.objects.all()

        return render(request, 'index.html', {
            'categories': categories,
            'products': products,
        })


class ProductsView(View):
    def get(self, request ):
        products = Product.objects.all()
        return render(request, 'product.html', {
            'products': products,
        })


class ProductDetailView(View):
    def get(self, request, id):
        product = Product.objects.get(id=id)
        images = product.images.all()

        related_products = Product.objects.filter(
            category=product.category
        ).exclude(id=product.id)[:3]

        return render(request, 'product_detail.html', {
            "product": product,
            "images": images,
            "related_products": related_products,
        })