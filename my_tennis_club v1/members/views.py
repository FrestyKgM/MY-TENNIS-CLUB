from django.http import HttpResponse 
from django.shortcuts import loader

# Create your views here.

def members(request):
    template = loader.get_template('myfirst.html')
    return HttpResponse(template.render())