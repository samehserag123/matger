from rest_framework.decorators import api_view
from rest_framework import generics
from rest_framework.response import Response
from .models import Product, Brand
from .serializers import ProductSerializer, BrandSerializer, BrandDetailSerializer, ProductDetailSerializer
from rest_framework.generics import ListAPIView , RetrieveAPIView, RetrieveUpdateDestroyAPIView
from django_filters.rest_framework import DjangoFilterBackend
from .mypagination import ProductPagination
from rest_framework import filters
from .myfilters import ProductFilter
from rest_framework.permissions import IsAuthenticated
from django.db.models import Avg, Count

@api_view(['GET'])
def product_list_api(request):
    query1 = Product.objects.all()
    #print(query)
    data1 = ProductSerializer(query1,many=True).data
    return Response({'data': data1})



#class ProductListApi(ListAPIView):
    #serializer_class = ProductSerializer
    #queryset = Product.objects.all()
    #pagination_class = ProductPagination
    #filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    #ordering_fields = ['price', 'brand']
    #filterset_class =  ProductFilter
    #filterset_fields = ['name']
    #permission_classes = [IsAuthenticated]

class ProductListApi(generics.ListCreateAPIView):
    serializer_class = ProductSerializer
    queryset = Product.objects.all()
    pagination_class = ProductPagination
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    ordering_fields = ['price', 'brand']
    filterset_class =  ProductFilter
    filterset_fields = ['name']
    permission_classes = [IsAuthenticated]


    def get_queryset(self):
        return Product.objects.select_related('brand')\
            .prefetch_related('product_review', 'tags', 'product_images')\
            .annotate(
                avg_review=Avg('product_review__rate'),
                reviews_count=Count('product_review')
            )




class ProductDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProductDetailSerializer
    queryset = Product.objects.all() 
    lookup_field = 'slug'   



class BrandApi(generics.ListAPIView):
    serializer_class = BrandSerializer
    queryset = Brand.objects.all()



class BrandDetailApi(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BrandDetailSerializer
    queryset = Brand.objects.all()
    lookup_field = 'slug'        
