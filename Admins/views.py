from django.shortcuts import render, redirect
from django.contrib import messages
from Users.models import UserRegister
# Create your views here.
def adminhome(request):
    return render(request , 'admins/adminhome.html')

def adminlogin(request):
    if request.method == 'POST':
        usermane=request.POST.get('username')
        password =request.POST.get('pwd')
        try:
         if usermane=='admin'  and password =='admin':
             print('admin login sucessfully--')
             return redirect('adminhome')
        except Exception as e:
            print(str(e))
            messages.success(request , 'Invalid Username or Password')
    return render(request , 'adminlogin.html')

def viewusers(request):
    details = UserRegister.objects.all()
    return render(request ,'admins/Viewusers.html' ,{'details' :details})

def activateuser(request):
    if request.method=='GET':    
        id =  request.GET.get('uid')       
        status='activated'
        UserRegister.objects.filter(id=id).update(status=status)
        details = UserRegister.objects.all()
    return render(request , 'admins/Viewusers.html', {'details' :details})
       


def deleteuser(request ):
    if request.method=='GET':
        id=request.GET.get('uid')
        UserRegister.objects.get(id=id).delete()
        details=UserRegister.objects.all()
    return render(request , 'admins/Viewusers.html' , {'details' : details})
       