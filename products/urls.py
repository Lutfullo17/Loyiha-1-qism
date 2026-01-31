from django.urls import path

from . import views


urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('category/<int:c_id>/filter/', views.ProductFilterView.as_view(), name='category-filter')

]
