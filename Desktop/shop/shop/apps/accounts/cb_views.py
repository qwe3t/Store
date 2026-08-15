from rest_framework.generics import GenericAPIView
import random
from django.core.mail import send_mail
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import SendOTPSerializer, VeryfyOTPSerializer
from rest_framework import status
from .models import User, OTPCode
from rest_framework.authtoken.models import Token
from django.utils import timezone
from datetime import timedelta
from .serializers import LoginSerializer, RegisterSerializers, ResetPasswordSerializer



class RegisterView(GenericAPIView):

    def post(self, request):
          serializers = RegisterSerializers(data=request.data)
          serializers.is_valid(raise_exception=True)

          email = serializers.validated_data['email']
          code = serializers.validated_data['code']
          password = serializers.validated_data['password']


          otp = OTPCode.objects.filter(email=email,  code=code).first()

          if otp is None:
              return Response({'error': 'Сначала запросите код'}, status=status.HTTP_401_UNAUTHORIZED)


          user = User.objects.filter(email=email).first()


          if user is not None:
              return Response({'error': 'Такой пользователь уже есть'})


          user = User.objects.create_user(email=email, password=password)
          Token.objects.create(user=user)

          otp.delete()

          return Response({'message': 'Добро пожаловать'}, status=status.HTTP_200_OK)




    
class LoginView(GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=status.HTTP_200_OK)





class VeryOTPView(APIView):
    def post(self, request):
        serializer = VeryfyOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        code = serializer.validated_data['code']

        otp = OTPCode.objects.filter(email=email, code=code,).first()

        if otp is None:
            return Response({'error':'Сначала запросите код'}, status=status.HTTP_200_OK)
        
        if otp.is_expired:
            otp.delete()
            return Response({'error':'Код истек, попросите новый'}, status=status.HTTP_400_BAD_REQUEST)
        


        return Response({"message": 'Код подтвержден'}, status=status.HTTP_200_OK)




class SendOTPCodeView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = SendOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']

        OTPCode.objects.filter(email=email).delete()

        code = str(random.randint(100000, 999999))

        OTPCode.objects.create(
            email = email,
            code = code,
            expire_at=timezone.now()+timedelta(minutes=5)
        )

        send_mail(
            subject='Ваш код потверждения APARTMENT',
            message=f'Ваш код: {code}',
            from_email='zufarabror@gmail.com',
            recipient_list=[email]
        )

        return Response('message : код отправлен', status=status.HTTP_200_OK)




class ResetPasswordView(APIView):
    def post(self, request):
        serializer = ResetPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        code = serializer.validated_data['code']
        new_password = serializer.validated_data['new_password']

        otp = OTPCode.objects.filter(email=email, code=code).first()

        if otp is None:
            return Response({'error': 'Сначала запросите код'}, status=status.HTTP_401_UNAUTHORIZED)

        if otp.is_expired:
            otp.delete()
            return Response({'error':'Пользователь не найден'}, status=status.HTTP_401_UNAUTHORIZED)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({'error': 'Пользователь не найден'})

        user.set_password(new_password)
        user.save()

        otp.delete()

        return Response({'message': 'Пароль изменен'}, status=status.HTTP_200_OK)
