from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.models import Group, User
from urllib3 import HTTPResponse
from rest_framework import permissions, viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.renderers import TemplateHTMLRenderer, JSONRenderer
from Pikchure.serializer import GroupSerializer, ImageModelSerializer, UserSerializer
from django.views.decorators.csrf import csrf_exempt
import logging
from PIL import Image

logger = logging.getLogger('Backend')
logger.setLevel(logging.DEBUG)

ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG)

formatter = logging.Formatter('%(asctime)s - %(name)s %(message)s')
ch.setFormatter(formatter)
logger.addHandler(ch)

# Create your views here.

class SvelteView(APIView):
    renderer_classes = [JSONRenderer, TemplateHTMLRenderer]
    template_name = "Pikchure/index.html"

    def get (self, request, format=None):
        return Response(status=status.HTTP_200_OK)
    
    def post(self, request, format=None):
        return Response(request.data, status=status.HTTP_200_OK)
    
class RunModel(APIView):
    def post(self, request, *args, **kwargs):
        serializer = ImageModelSerializer(data=request.data)
        if serializer.is_valid():
            response = request.post("http://localhost:8001/modelapi", data=serializer.data)            

            return response

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class RunModelMock(APIView):
    def post(self, request, *args, **kwargs):
        serializer = ImageModelSerializer(data=request.data)
        if serializer.is_valid():
            test_image = Image.open(r"../static/images/Image_test.png")
            response = HTTPResponse(test_image, status=status.HTTP_200_OK)      

            return response

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# @api_view(["GET", "POST"])
# @csrf_exempt
# def SvelteView(request):

#     match request.method:
#         case "GET":
#             return render(request, "Pikchure/index.html")

#         case "POST":
#             logger.info("Change this text to see livelogging")
#             return Response(request.data, status=status.HTTP_200_OK)
#         case _:
#             return Response(status=status.HTTP_400_BAD_REQUEST)

# class UserViewSet(TemplateView, viewsets.ModelViewSet):
#     template_name = "Pikchure/index.html"
#     queryset = User.objects.all().order_by("-date_joined")
#     serializer_class = UserSerializer
#     permission_classes = [permissions.IsAuthenticated]

# class GroupViewSet(TemplateView, viewsets.ModelViewSet):
#     template_name = "Pikchure/index.html"
#     queryset = Group.objects.all().order_by("name")
#     serializer_class = GroupSerializer
#     permission_classes = [permissions.IsAuthenticated]
    