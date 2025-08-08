from django.shortcuts import render,HttpResponse

# Create your views here.
def homePage(request):
    context={
        'name':'Geetha',
        'stud_id':6748,
        'branch':'DS',
        'email_id':'geethagmail.com',
        'college':'MallaReddy',
        'phone':7578396847
    }
    return render(request, 'index.html',context)
def aboutUs(request):
    return render(request, 'about.html')
def Service(request):
    return render(request, 'service.html')
def Contact(request):
    return render(request, 'contact.html')

#write logic for addition of two number
def addition(request):
    if request.method == 'POST':
        var1 = int(request.POST['fvalue1'])
        var2 = int(request.POST['fvalue2'])
        result = var1 + var2
    return render(request, 'result.html',{'result':result})