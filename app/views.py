from django.shortcuts import render


# Create your views here.
def ganga(request):
    return render(request,'ganga.html')
def test(request):
    return render(request,'test.html')
def test1(request):
    return render(request,'test1.html')
def test2(request):
    return render(request,'test2.html')
def test3(request):
    return render(request,'test3.html')