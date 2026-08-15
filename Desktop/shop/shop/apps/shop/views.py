from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.decorators import permission_classes
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated, IsAuthenticatedOrReadOnly
from .models import Product, Brand
from .serializers import ProductSerializer, BrandSerializer
from rest_framework import status


@api_view(['GET'])
@permission_classes([AllowAny])
def products_list(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def product_detail(request, pk):
    product = Product.objects.get(pk=pk)
    serializer = ProductSerializer(product)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["PUT"])
@permission_classes([IsAdminUser])
def product_put(request, pk):
    product = Product.objects.get(pk=pk)
    serializer = ProductSerializer(data=request.data, instance=product)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,)
    return Response(serializer.errors, status=status.HTTP_200_OK)


@api_view(["DELETE"])
@permission_classes([IsAdminUser])
def product_delete(request, pk):
    product = Product.objects.get(pk=pk)
    product.delete()
    return Response({"message": "No content"}, status=status.HTTP_204_NO_CONTENT)


@api_view(['POST'])
@permission_classes([IsAdminUser])
def product_create(request):
    serializer = ProductSerializer(data=request.data)
    print("working")
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_201_CREATED)




@api_view(['GET'])
@permission_classes([AllowAny])
def brands_list(request):
    brands = Brand.objects.all()
    serializer = BrandSerializer(brands, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def brands_detail(request, pk):
    brands = Brand.objects.get(pk=pk)
    serializer = BrandSerializer(brands)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["PUT"])
@permission_classes([IsAdminUser])
def brands_put(request, pk):
    brands = Brand.objects.get(pk=pk)
    serializer = BrandSerializer(data=request.data, instance=brands)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,)
    return Response(serializer.errors, status=status.HTTP_200_OK)


@api_view(["DELETE"])
@permission_classes([IsAdminUser])
def brands_delete(request, pk):
    brands = Brand.objects.get(pk=pk)
    brands.delete()
    return Response({"message": "No content"}, status=status.HTTP_204_NO_CONTENT)


@api_view(['POST'])
@permission_classes([IsAdminUser])
def brands_create(request):
    serializer = BrandSerializer(data=request.data)
    print("working")
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_201_CREATED)
