from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'index.html')

def geom(request):
    return render(request, 'geomap.html')