from django.contrib.auth import login
from django.shortcuts import get_object_or_404, render

# Create your views here.
from . models import User
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import generics, status
from .serializers import UserSerializer,LoginSerializer
class RegisterUser(generics.CreateAPIView):
    permission_classes = [AllowAny]
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
from rest_framework.views import APIView, Response

class LoginUser(APIView):
    permission_classes = [AllowAny]
    serializer_class = LoginSerializer

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        user = get_object_or_404(User, email=email)
        if user is None or not user.check_password(password):
            return Response({'error': 'Invalid email or password'}, status=400)

        login(request, user)
        
     

        return Response({'message': 'Login successful'}, status=status.HTTP_200_OK)
from django.contrib.auth import logout
class LogoutUser(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        logout(request)
       
        return Response({'message': 'Logout successful'}, status=status.HTTP_200_OK)

class TestView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({'message': 'You are authenticated'}, status=status.HTTP_200_OK)


