from rest_framework.decorators import api_view, permission_classes
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token
from rest_framework import status

from .serializers import LoginSerializer , RegisterSerializers , ProfileSerializers ,ChangePasswordSerializer , DeactivateSerializer , serializers

@api_view(['POST'])
@permission_classes([AllowAny])
def custom_login (request):
    serializers = LoginSerializer(data=request.data)
    serializers.is_valid(raise_exception=True)

    return Response(serializers.validated_data, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([AllowAny])
def custom_register (request):
    serializers = RegisterSerializers(data=request.data)
    serializers.is_valid(raise_exception=True)
    serializers.save()
    return Response(serializers.data, status=status.HTTP_201_CREATED)


@api_view(['GET', 'PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def profile(request):
    user = request.user
    if request.method == 'GET':
        serializer = ProfileSerializers(user)
        return Response(serializer.data)
    
    if request.method in ['PUT', 'PATCH']:
        serializer = ProfileSerializers(user, request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request: Request):
    serializer = ChangePasswordSerializer(data=request.data,context={"request": request})
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response({"detail": "Pssword changed successfully."}, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request: Request):
    user = request.user
    Token.objects.filter(user=user).delete()
    return Response({"detail": "Вы успешно вышли из системы."}, status=status.HTTP_204_NO_CONTENT)



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def deactivate(request):
    serializer = DeactivateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    if not serializer.validated_data['confirm']:
        raise serializers.ValidationError()
    
    user = request.user
    user.is_active = False
    user.save()
    return Response({"detail": "Вы аккаунт был деактивирован."}, status=status.HTTP_204_NO_CONTENT)