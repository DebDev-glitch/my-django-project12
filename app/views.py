from django.shortcuts import render

# Create your views here.
def spiderman(request):
    return render(request,'bootstrap.html')

def onepeice(request):
    return render(request,'onepeice.html')
