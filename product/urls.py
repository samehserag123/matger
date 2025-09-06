from django.urls import path
from . import views
from .views import ProductList, ProductDetail, add_review, BrandList, BrandDetail, Product_list_debug  , product_list_with_ajax 
from .api import product_list_api, ProductListApi, ProductDetailAPI, BrandApi, BrandDetailApi
from .views import product_video_view
#from .views import create_review




app_name = 'product'


urlpatterns = [
    path('', product_list_with_ajax, name='product_list2'),
    #path('', list, name='product_list2'),
    path('product-video.html', views.product_video_view, name='product_video'),


    #api
    #path('api/list',product_list_api, name='product_list'),
    path('api/list/cbv/brands', BrandApi.as_view()),
    path('api/list/cbv/brands/<slug:slug>', BrandDetailApi.as_view()),
    path('api/list/', ProductListApi.as_view(), name='product_list'),
    path('api/list/cbv', ProductListApi.as_view()),  
    path('api/list/cbv/<slug:slug>', ProductDetailAPI.as_view()),
   

   # path('', ProductList.as_view(),name='product_list'),
    path('debug', Product_list_debug, name='product_list_debug'),

    path('<slug:slug>', ProductDetail.as_view(),name='product_detail'),
    path('<slug:slug>/add-review',add_review ,name='add_review'),
    path('brands/', BrandList.as_view(),name='brand_list'),
    path('brands/<slug:slug>',BrandDetail.as_view(), name='brand_detail' ),

    #path('reviews/create/', create_review, name='create_review'),


]