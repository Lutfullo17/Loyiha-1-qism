from django.shortcuts import render
from django.views import View
from products.models import Category, Product


class HomeView(View):
    def get(self, request):
        categories = Category.objects.all()
        products = Product.objects.all()

        return render(request, 'index.html', {
            'categories': categories,
            'products': products,
        })


class ProductFilterView(View):
    def get(self, request, c_id):
        category = Category.objects.get(id=c_id)
        products = category.products.all()
        return render(request, 'index.html', {
            'products': products,
        })

    