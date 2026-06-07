from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class HelloWorldView(APIView):
    """
    Simple Hello World API endpoint.
    """

    def get(self, request):
        """
        Handle GET request and return hello message.
        """
        return Response({"message": "Hello, World!"}, status=status.HTTP_200_OK)
