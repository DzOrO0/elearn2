from django.shortcuts import render,redirect
from django.views import View
from instructor.models import Courses,User,Kart
from instructor.forms import InstructorCreateForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse









class StudentRegister(View):
    def get(slef,request):
        form=InstructorCreateForm()
        return render(request,'student_register.html',{'form':form})
    # def post(self,request):
    #     fname = request.POST.get("firstname")
    #     email = request.POST.get("email")
    #     username = request.POST.get("username")
    #     psw = request.POST.get("password")
    #     try:
    #         User.objects.create_user(first_name=fname,username=username,email=email,password=psw)
    #         messages.success(request,"Successfull")
    #         return redirect("slogin")
    #     except:
    #         messages.warning(request,"registeration failed")
    #         return redirect("sreg")
    def post(self,request):
        form=InstructorCreateForm(request.POST)
        if form.is_valid():
            User.objects.create_user(**form.cleaned_data)
            messages.success(request,"Registered Successfully Login Now")
            return redirect("slogin")
        else:
            messages.warning(request,"registeration failed")
            return redirect("sreg")




class StudentLogin(View):
    def get(slef,request):
        form=InstructorCreateForm()
        return render(request,'student_register.html',{'form':form})
    def post(self,request):
        print(request.POST)
        username=request.POST.get("username")
        psw=request.POST.get("password")
        res=authenticate(request,username=username,password=psw)
        if res:
            login(request,res)
            if res.role == "student":
                return redirect("shome")
            else:
                return redirect("insreg")
        else:
            return HttpResponse("failed")
            
            
        

class StudentView(View):
    def get(self,request):
        courses=Courses.objects.all()
        user=request.user
        return render(request,'student_home.html',{"courses":courses,"user":user})


class CourseDetailView(View):
    def get(self,request,**kwargs):
        courses=Courses.objects.get(id=kwargs.get("id"))
        return render (request,'course_detail.html',{"cours":courses})
    


class AddToCartView(View):
    def get(self,request,**kwargs):
        course_instance=Courses.objects.get(id=kwargs.get("id"))
        user_instance=request.user
        #now we need to add this course to cart table using the courseand user instances here we use et or create method fo models 
        #ie get or create checks whether this course exist in cart table if not creates a record
        res_instance,created=Kart.objects.get_or_create(course_instance=course_instance,user_instance=user_instance)
        print(res_instance,created)
        return redirect("shome")
