from django.shortcuts import render

# Create your views here.
from datetime import datetime
from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello from Django!")

def current_time(request):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render(request, "core/time.html", {"now": now})

