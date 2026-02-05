from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Vista HOME</h1><p><a href='/about/'>Ir a About</a></p>")

def about(request):
    return HttpResponse("<h1>Vista ABOUT</h1><p><a href='/'>Ir a Home</a></p>")