from django.shortcuts import render,redirect

from django.views.generic import View

from django.utils import timezone 
 
from myapp.forms import CategoryForm,TransactionForm,TransactonFilterForm,RegistrationForm,LogInform

from myapp.models import Category,Transactions

from django.db.models import Sum,Avg,Min,Max,Count

from django.contrib.auth import authenticate,login,logout

from django.contrib import messages

from django.utils.decorators import method_decorator

from myapp.decorators import signin_required

# function decorator to method_dec


#utility module
#divwert to get post
@method_decorator(signin_required,name="dispatch")
class CategoryCreateView(View):

    def get(self,request,*args,**kwargs):

        if not request.user.is_authenticated:
            messages.error(request,"invalid session pls login")
            return redirect("signin")
  
        form_instance=CategoryForm(user=request.user)

        qs=Category.objects.filter(owner=request.user)  #in first iam add objects.all for list all the category
                                                         #now it change to filter to get exact user catergory

        return render(request,"category_add.html",{"form":form_instance,"categories":qs})
    

    def post(self,request,*args,**kwargs):

        if not request.user.is_authenticated:
            messages.error(request,"invalid session pls login")
            return redirect("signin")
    
        form_instance=CategoryForm(request.POST,user=request.user,files=request.FILES) #,user=request.user

        if form_instance.is_valid():

            form_instance.instance.owner=request.user   #instance mean object category model  Ctegoryfild   value put owner feld     # category save chayyubo owner venam (field :name, budget)frontentil pass chayumila karanam user alredy login 
            
            form_instance.save()
            
            # data=form_instance.cleaned_data
            # no need for orm query when it is valid save
            # Category.objects.create(**data,owner=request.user)

            return redirect("category-add")
        
        else:

            return render(request,"category_add.html",{"form":form_instance})

          

# localhost:8000/category/<int:pk>/change

@method_decorator(signin_required,name="dispatch")
class CategoryEditView(View):

    def get(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        category_object=Category.objects.get(id=id)

        form_instance=CategoryForm(instance=category_object,user=request.user)

        return render(request,"category_edit.html",{"form":form_instance})
    

    def post(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        Cat_obj=Category.objects.get(id=id)

        form_instance=CategoryForm(request.POST,instance=Cat_obj,user=request.user) #if we add istance it will update other wise create

        if form_instance.is_valid():

            form_instance.save()

            return redirect("category-add")
        
        else:

            return render(request,"category_edit.html",{"form":form_instance}) 


@method_decorator(signin_required,name="dispatch")
class CategoryDeleteView(View):

    def get(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        Category.objects.get(id=id).delete()

        return redirect("category-add")
    

@method_decorator(signin_required,name="dispatch")
class TransactionCreateView(View):

    def get(self,request,*args,**kwargs):

        form_instance=TransactionForm()

        cur_month=timezone.now().month

        cur_year=timezone.now().year

        categories=Category.objects.filter(owner=request.user) 
                                                                                                   #new add
        qs=Transactions.objects.filter(created_date__month=cur_month,created_date__year=cur_year,owner=request.user)
                                                                                                # not all transaction owner transaction

        return render(request,"transaction_add.html",{"form":form_instance,"transactions":qs,"categories": categories})
    
    def post(self,request,*args,**kwargs):

        form_instance=TransactionForm(request.POST)

        if form_instance.is_valid():

            # added new

            # form_instance is form is want tobe modelform.instance means trans_obj instance=model transaction which feild (owner)

            form_instance.instance.owner=request.user  #here we can see the owner

            form_instance.save()

            return redirect("transaction-add")
        
        else:

            return render(request,"transaction_add.html",{"form":form_instance})
        

# localhost:8000/<int:pk>/change/
@method_decorator(signin_required,name="dispatch")
class TransactionUpdateView(View):

    def get(self,request,*args,**kwargs):

        id=kwargs.get("pk")  #get is a method

        trans_obj=Transactions.objects.get(id=id)

        form_instance=TransactionForm(instance=trans_obj) #when it is dictionary we want to add initial
                                                          #here form instance is an object so instance=


        return render(request,"transaction_edit.html",{"form":form_instance})
    
    def post(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        transe_obj=Transactions.objects.get(id=id)

        form_instance=TransactionForm(request.POST,instance=transe_obj)

        if form_instance.is_valid():

            form_instance.save()

            return redirect("transaction-add")
        
        else:

            return render(request,"transaction_edit.html",{"form":form_instance})


@method_decorator(signin_required,name="dispatch")
class TransactionDeleteView(View):

    def get(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        Transactions.objects.get(id=id).delete() #method

        return redirect("transaction-add")

@method_decorator(signin_required,name="dispatch")
class ExpenseSummeryView(View):

    def get(self,request,*args,**kwargs):

        cur_month=timezone.now().month

        cur_year=timezone.now().year

        qs=Transactions.objects.filter(created_date__month=cur_month,created_date__year=cur_year,owner=request.user)
        
        total_expense=qs.values("amount").aggregate(total=Sum("amount"))
        
        category_summary=qs.values("category_object__name").annotate(total=Sum("amount"))

        payment_summary=qs.values("payment_method").annotate(total=Sum("amount"))

        print(payment_summary)

        # print(total_expense)  #{'total': 9640}dic

        data={

            "total_expense":total_expense.get("total"),

            "category_summary":category_summary,

            "payment_summary":payment_summary
        }


        return render(request,"expense_summary.html",data)

           #qs had it perticular month 
           #perticuler column get is (value("amount is the row that 
           #we want to sum (aggraget function is use to get sum 
           #wihch function to apply(sum)which colomn sum(amount))")
           #totalexpence=qs.values("amount").aggraget(total=sum("amount"))
           #total was a variable

@method_decorator(signin_required,name="dispatch")
class TransactionSummaryView(View):

     def get(self,request,*args,**kwargs):

        form_instance=TransactonFilterForm()

        cur_month=timezone.now().month

        cur_year=timezone.now().year

        # print("printing",request.GET) #printing <QueryDict: {'start_date': ['2025-05-05'], 'end_date': ['2025-05-06']}>

        if "start_date" in request.GET and "end_date" in request.GET:

            st_date=request.GET.get("start_date")

            end_date=request.GET.get("end_date")

            qs=Transactions.objects.filter(

                                           created_date__gte=st_date,
                                           created_date__lte=end_date

                                          )

        else:

            qs=Transactions.objects.filter(

                                        created_date__month=cur_month,
                                        created_date__year=cur_year

                                          )
            
       
        
        return render(request,"transaction_summary.html",{"transactions":qs,"form":form_instance})
     



# >(___gte) field lookups
# <(__lt)
# >=__gte
# __range()

class ChartView(View):

    def get(self,request,*args,**kwargs):

        return render(request,"chart.html")
    

class SignUpView(View):

    def get(self,request,*args,**kwargs):

        form_instance=RegistrationForm()

        return render(request,"register.html",{"form":form_instance})
    
    def post(self,request,*args,**kwargs):

        form_instance=RegistrationForm(request.POST)

        if form_instance.is_valid():

            # data=form_instance.cleand_data
            # User_obj.create(**data)

            form_instance.save()

            messages.success(request,"account create successfully")

            print("account create successful")

            return redirect("signin")

        else:

            print("accont create failed")

            messages.error(request,"failed to create account")

            return render(request,"register.html",{"form":form_instance})
        

class SignInView(View):

    def get(self,request,*args,**kwargs):  #self is used to point out current instance(super reffer perant)

        form_instance=LogInform()

        return render(request,"login.html",{"form":form_instance})
    
    def post(self,request,*args,**kwargs):
    #step1-extractuser nameandpassword from loginform

        form_instance=LogInform(request.POST)
 
         #step2-authenticate user with username,password

        if form_instance.is_valid(): #true/false

            data=form_instance.cleaned_data #{"username":"django","password":"password@123"}
            user_obj=authenticate(request,**data)          
           
            #2 user_obj=authenticate(request,**form_instance.cleaned_data)

            #1u_name=data.get("username")#django
            # pwd=data.get("password")#password@123
            # user_obj=authenticate(request,username=u_name,password=pwd)#name is valid

         
            #step3-start the session

            if user_obj: #undengil Condition

                login(request,user_obj)

                messages.success(request,"login successfully")

                return redirect("summary")
            
            messages.error(request,"failed to login")

            return render(request,"login.html",{"form":form_instance})

@method_decorator(signin_required,name="dispatch")
class SignOutView(View):

    def get(self,request,*args,**kwargs):

        logout(request)

        return redirect("signin")

            
            
        
        


    
    

        