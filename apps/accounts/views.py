from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import SignupSerializer, LoginSerializer, UserDetailSerializer,ChangePasswordSerializer,ForgotPasswordSerializer, ResetPasswordSerializer,ResendOTPSerializer
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
import random



from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.contrib.auth import authenticate
from .serializers import SignupSerializer, LoginSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import generics, status
from rest_framework.decorators import action

#SIGNUP API


class SignupView(generics.CreateAPIView):
   # permission_classes = [IsAuthenticated]

    serializer_class = SignupSerializer

    #@action(detail=True,methods=['post'])
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():

            serializer.is_valid(raise_exception=True)

            user = serializer.save()

            # Get user data
            user_data = UserDetailSerializer(user).data

            # # Generate JWT tokens
            # refresh = RefreshToken.for_user(user)
            # user_data["refresh"] = str(refresh)
            # user_data["access"] = str(refresh.access_token)

            # # Get lifetime from settings
            # access_lifetime = api_settings.ACCESS_TOKEN_LIFETIME
            # # Convert to seconds
            # user_data['expiry_token_in'] = int(access_lifetime.total_seconds())

            return Response(
                {"message": "User registered successfully!",
                    "success": "true",   "data": user_data},
                status=status.HTTP_201_CREATED
            )
        # print("******************")
        # print(serializer.errors.keys())
        # print("******************")
        # print(serializer.errors.values())
        # print("******************")

        error_key = next(iter(serializer.errors))
        error_str = next(iter(serializer.errors.values()))[0]
        errorMsg = f"{error_key}:- {error_str}"
        return Response(
            {"message": errorMsg, "success": "false"},
            status=status.HTTP_201_CREATED
        )
    

# @api_view(['POST'])
# def signup(request):
#     serializer = SignupSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response({"message": "User registered successfully!","success":"true"}, status=status.HTTP_201_CREATED)
                     
#     error_str = next(iter(serializer.errors.values()))[0]
#     return Response({"message": error_str,"success":"false"}, status=status.HTTP_400_BAD_REQUEST)




class LoginView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    serializer_class = LoginSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            phone = serializer.validated_data['phone']
            password = serializer.validated_data['password']
            user = authenticate(phone=phone, password=password)

            if user is not None:
                user_data = UserDetailSerializer(user).data

                # Generate JWT tokens
                refresh = RefreshToken.for_user(user)
                user_data["refresh"] = str(refresh)
                user_data["access"] = str(refresh.access_token)
            
                # Get lifetime from settings
                access_lifetime = api_settings.ACCESS_TOKEN_LIFETIME
                # Convert to seconds
                user_data['expiry_token_in'] = int(access_lifetime.total_seconds())

                return Response({"message": "Login successful", "success": "true", "data": user_data})
            return Response({"message": "Invalid credentials", "success": "false"}, status=status.HTTP_400_BAD_REQUEST)

        error_str = next(iter(serializer.errors.values()))[0]
        return Response(
            {"message": error_str, "success": "false"},
            status=status.HTTP_400_BAD_REQUEST
        )

#CHANGE PASSWORD API
class ChangePasswordView(generics.UpdateAPIView):
    serializer_class = ChangePasswordSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user   # 🔥 Fix

    def update(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        old_password = serializer.validated_data['old_password']
        new_password = serializer.validated_data['new_password']

        user = self.get_object()

        if not user.check_password(old_password):
            return Response(
                {"message": "Old password is incorrect", "success": False},
                status=status.HTTP_400_BAD_REQUEST
            )

        user.set_password(new_password)
        user.save()

        return Response(
            {"message": "Password changed successfully!", "success": True},
            status=status.HTTP_200_OK
        )


#
class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        user = request.user
        user_data = UserDetailSerializer(user).data
         # Generate JWT tokens
        refresh = RefreshToken.for_user(user)
        user_data["refresh"] = str(refresh)
        user_data["access"] = str(refresh.access_token)
            
        # Get lifetime from settings
        access_lifetime = api_settings.ACCESS_TOKEN_LIFETIME
        # Convert to seconds
        user_data['expiry_token_in'] = int(access_lifetime.total_seconds())

        return Response({"message": "User Data", "success": "true", "data": user_data})



        return Response({
            "id": user.id,
            "username": user.username,
            "email": user.email,
        })

# #Login API
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def login(request):
#     serializer = LoginSerializer(data=request.data)

#     if serializer.is_valid():
#         phone = serializer.validated_data['phone']
#         password = serializer.validated_data['password']
#         user = authenticate(phone=phone, password=password)
#         if user:
#             # token, created = Token.objects.get_or_create(user=user)
#             # print("MIlaaaaaa", token)

#             user_data = UserDetailSerializer(user).data
#             return Response({"message": "Login successful","success":"true","user_data":user_data})
#         return Response({"message": "Invalid credentials","success":"false"}, status=status.HTTP_400_BAD_REQUEST)
#     # print("MIlaaaa",serializer.errors)
#     error_str = next(iter(serializer.errors.values()))[0]
#     return Response({"message": error_str,"success":"false"}, status=status.HTTP_400_BAD_REQUEST)



#  #CHANGE PASSWORD API
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def change_password(request):

#     serializer = ChangePasswordSerializer(data=request.data)
#     if serializer.is_valid():
#         old_password = serializer.validated_data['old_password']
#         new_password = serializer.validated_data['new_password']
#         user = request.user
#         print("MIlaaaaaa",request.user, request.user.is_authenticated)

#         if not user.check_password(old_password):
#             return Response({"message": "Old password is incorrect","success":"false"}, status=status.HTTP_400_BAD_REQUEST)

#         user.set_password(new_password)
#         user.save()
#         return Response({"message": "Password changed successfully!","success":"true"}, status=status.HTTP_200_OK)


#     error_str = next(iter(serializer.errors.values()))[0]
#     return Response({"message": error_str,"success":"false"}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    try:
        refresh_token = request.data["refresh"]
        print("milaaaa")
        if refresh_token:
            print("Oooooo")

            token = RefreshToken(refresh_token)
            token.blacklist()
        return Response({"message": "Successfully logged out. Please discard your tokens.","success":"true"}, status=status.HTTP_200_OK)

    except Exception:
        # return Response({"message": "Already logged out","success":"true"}, status=status.HTTP_200_OK)
        return Response({"message": "Successfully logged out. Please discard your tokens.","success":"true"}, status=status.HTTP_200_OK)

        # return Response({"message": "Successfully logged out. Please discard your tokens.","success":"true"}, status=status.HTTP_200_OK)




# Temporary in-memory store for codes (use DB or cache in production)
reset_codes = {}
from django.contrib.auth import get_user_model
@api_view(['POST'])
def forgot_password(request):
    serializer = ForgotPasswordSerializer(data=request.data)
    if serializer.is_valid():
        phone = serializer.validated_data['phone']
        try:
            User = get_user_model()
            user = User.objects.get(phone=phone)
        except User.DoesNotExist:
            return Response({"message": "User not found","success":"false"}, status=status.HTTP_404_NOT_FOUND)


        code = str(random.randint(100000, 999999))  # 6-digit code
        reset_codes[phone] = code

        # In production: send via SMS/email
        return Response({"message": "Reset code generated!","success":"true","code": code}, status=status.HTTP_200_OK)

    error_str = next(iter(serializer.errors.values()))[0]
    return Response({"message": error_str,"success":"false"}, status=status.HTTP_400_BAD_REQUEST)



@api_view(['POST'])

def reset_password(request):
    serializer = ResetPasswordSerializer(data=request.data)
    if serializer.is_valid():
        phone = serializer.validated_data['phone']
        code = serializer.validated_data['code']
        new_password = serializer.validated_data['new_password']

        if reset_codes.get(phone) != code:
            return Response({"message": "Invalid reset code","success":"false"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            User = get_user_model()
            user = User.objects.get(phone=phone)
        except User.DoesNotExist:
            return Response({"message": "User not found","success":"false"}, status=status.HTTP_404_NOT_FOUND)

        user.set_password(new_password)
        user.save()
        reset_codes.pop(phone, None)  # clear code
        return Response({"message": "Password reset successful!","success":"true","code": code}, status=status.HTTP_200_OK)

    error_str = next(iter(serializer.errors.values()))[0]
    return Response({"message": error_str,"success":"false"}, status=status.HTTP_400_BAD_REQUEST)


# Temporary store for OTPs (use DB or cache in production)
otp_store = {}

@api_view(['POST'])
def resend_otp(request):
    serializer = ResendOTPSerializer(data=request.data)
    if serializer.is_valid():
        phone = serializer.validated_data['phone']
        try:
            User = get_user_model()
            user = User.objects.get(phone=phone)
        except User.DoesNotExist:
            return Response({"message": "User not found","success":"false"}, status=status.HTTP_404_NOT_FOUND)

        # Generate new OTP or reuse existing one
        otp = str(random.randint(100000, 999999))
        otp_store[phone] = otp

        # In production: send via SMS/email
        return Response({"message":  "OTP resent successfully","success":"true","code": otp}, status=status.HTTP_200_OK)

        
    error_str = next(iter(serializer.errors.values()))[0]
    return Response({"message": error_str,"success":"false"}, status=status.HTTP_400_BAD_REQUEST)





##*****************Start******************
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer,TokenRefreshSerializer
from rest_framework.response import Response
from rest_framework_simplejwt.settings import api_settings

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        
        # Add custom fields
        data['phone'] = self.user.phone
        # data['email'] = self.user.email
        data['message'] = "Login successful!"
        
        return data

# from rest_framework.response import Response
# from rest_framework import status
# from rest_framework_simplejwt.views import TokenObtainPairView
# from rest_framework_simplejwt.settings import api_settings
from rest_framework.exceptions import AuthenticationFailed

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

    def post(self, request, *args, **kwargs):
        try:
            response = super().post(request, *args, **kwargs)

            # Token expiry
            access_lifetime = api_settings.ACCESS_TOKEN_LIFETIME
            response.data['expiry_token_in'] = int(access_lifetime.total_seconds())

            return Response({
                "success": True,
                "message": "Token generated!",
                "data": response.data
            }, status=status.HTTP_200_OK)

        except AuthenticationFailed:
            return Response({
                "success": False,
                "message": "Invalid credentials"
            }, status=status.HTTP_200_OK)
    

class CustomTokenRefreshView(TokenRefreshView):
    # serializer_class = TokenRefreshSerializer

    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data.get("refresh")

            if not refresh_token:
                return Response({"message": "Refresh token required","success":"false"}, status=status.HTTP_400_BAD_REQUEST)

            refresh = RefreshToken(refresh_token)
            access = refresh.access_token
            print("MIlaaa token")

            # Get lifetime from settings
            access_lifetime = api_settings.ACCESS_TOKEN_LIFETIME

            resDict = {"refresh": str(refresh),"access":str(access),"expiry_token_in": access_lifetime.total_seconds()}
            response = {"message":"Token refreshed","success":"true", "user_data": resDict}
            return Response(response, status=status.HTTP_200_OK)

        except Exception as e:
            print(f"MIlaaa token{e}")

            return Response({"message":"Invalid or expired refresh token","success":"false"}, status=status.HTTP_401_UNAUTHORIZED)

         
##*****************End******************


