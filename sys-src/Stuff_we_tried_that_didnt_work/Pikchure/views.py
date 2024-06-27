from django.shortcuts import render, redirect
from django.views.generic import TemplateView
from django.contrib.auth.models import Group, User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Permission, User
from django.template.defaulttags import register
from django.conf import settings
from urllib3 import HTTPResponse
from rest_framework import permissions, viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.renderers import TemplateHTMLRenderer, JSONRenderer
from rest_framework.permissions import IsAuthenticated
from Pikchure.serializer import GroupSerializer, ImageModelSerializer, UserSerializer
from django.views.decorators.csrf import csrf_exempt
import logging
import re
from PIL import Image

logger = logging.getLogger('Backend')
logger.setLevel(logging.DEBUG)

ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG)

formatter = logging.Formatter('%(asctime)s - %(name)s %(message)s')
ch.setFormatter(formatter)
logger.addHandler(ch)

@register.filter
def get_item(dictionary, key):
    return dictionary.get(key)

@register.filter
def isUnorderedList(value):
    return str(value).find('<ul>') != -1

@register.filter
def reformatUnorderedList(value):
    value = str(value)
    try:
        value = re.sub(r"^<ul>", '<ul class="list-unstyled text-muted"', value)
    except:
        pass

    return value 

# Create your views here.

def signup(request):
    logger.info("XXX: {}".format(request.method))
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/accounts/login')

    elif request.method == 'GET':
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

@login_required
def index(request):
    return render(request, "Pikchure/index.html")

class SvelteView(APIView):
    renderer_classes = [JSONRenderer, TemplateHTMLRenderer]
    # permission_classes = [IsAuthenticated]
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
    