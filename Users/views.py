from django.shortcuts import render, redirect
from Users.forms import User_Register_Form
from django.contrib import messages
from Users.models import UserRegister , image_upload
from django.conf import settings
from django.core.files.storage import FileSystemStorage
import os
from PIL import Image , ImageChops , ImageEnhance
import numpy as np
# Create your views here.
def base(request):
    return render(request , 'home.html')

def User_Register(request):
    forms=User_Register_Form()
    if request.method =="POST":
        form = User_Register_Form(request.POST , request.FILES)
        if form.is_valid():
            form.save()
            print('data saved sucessfully---')
            messages.success(request, 'Data Saved sucessfully!--- You can goto Login Now...')
            return redirect('register')
        else:
            print('form is not valid')
            messages.success(request, 'data is not saved!--Please Try Again---')
    return render(request , 'Register.html' , {'forms':forms})
        
        
        


def userlogin(request):
   
    if request.method =='POST':
        username=request.POST.get('username')
        password = request.POST.get('pwd')
        print(f'The Username: {username} and The Password:{password}')
        try:
            check = UserRegister.objects.get(username=username , password=password)
            status =check.status
            if status=='activated' :
                request.session['id']=check.id
                request.session['name'] =check.name
                request.session['email']=check.email
                request.session['mobile_no'] =check.mobile_no
                print(f'The Login userid is {check.id} and Username is {username}')
                return render(request , 'Users/userhome.html')
            else:
                messages.success(request , 'User Is Not Authorised By Admin--')
                 
        except Exception as e:
            print('the exception is:', str(e))
            messages.success(request , 'Invalid Username And Password---')
        
    else:
        print('something error')
    return render(request , 'userlogin.html')

def userhome(request):
    return render(request, 'Users/userhome.html')

def Predication(request):
    from tensorflow.keras.models import load_model
    result = None
    saved_image_path=None
    
    if request.method =='POST':
        
        image1=request.FILES.get('path1')
        file_path = FileSystemStorage(location='media')
        
        if image1:
            # Save the uploaded image
            image_instance = image_upload.objects.create(image=image1)
            image_id = image_instance.id
            
        saved_image_path = 'media/' + os.path.basename(image_instance.image.path)
        
        saved_path = file_path.save(image1.name , image1)
        print('the path is ', saved_path)
        
        image_saved_to = 'media/'+saved_path
        print('the image location is ' , image_saved_to)
        
        i =image1.name
        image_predication_full_path= os.path.join(settings.MEDIA_ROOT , i)
        print('the path of the imageisiii', image_predication_full_path)
        
        def convert_to_ela_image(path, quality):
          temp_filename = 'temp_file_name.jpg'
          ela_filename = 'temp_ela.png'
    
          image = Image.open(path).convert('RGB')
          image.save(temp_filename, 'JPEG', quality = quality)
          temp_image = Image.open(temp_filename)
          ela_image = ImageChops.difference(image, temp_image)
          extrema = ela_image.getextrema()
          max_diff = max([ex[1] for ex in extrema])
          if max_diff == 0:
            max_diff = 1
          scale = 255.0 / max_diff
    
          ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)
    
          return ela_image
      
        class_names = ['fake', 'real']
        image_size = (128, 128)
        
        def prepare_image(image_path):
          return np.array(convert_to_ela_image(image_path, 90).resize(image_size)).flatten() / 255.0
        
        real_image_path = image_predication_full_path
        
        image = prepare_image(real_image_path)
        
        image = image.reshape(-1, 128, 128, 3)
        
        path2 =settings.MEDIA_ROOT+'//'+'model/model_casia_run1.h5'
        
        model =load_model(path2)
        
        y_pred = model.predict(image)
        
        y_pred_class = np.argmax(y_pred, axis = 1)[0]
        
        result =(f' {class_names[y_pred_class]} image and the  Confidence: {np.amax(y_pred) * 100:0.2f} %')
        
    context={
            'result' : result , 
            'saved_image_path': saved_image_path,
            } 
        
    return render(request , 'Users/Predication.html' , context)