from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    
    if response is not None:
        if response.status_code == 401:
            return Response(
                {"message": "Authentication failed. Please login again.","success":"false","need":"relogin"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if response.status_code == 403:
            return Response(
                {"message": "You do not have permission to perform this action.","success":"false"},
                status=status.HTTP_403_FORBIDDEN
            )

    return response