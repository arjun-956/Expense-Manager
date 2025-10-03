from django import forms

from myapp.models import Category,Transactions

from django.contrib.auth.models import User

from django.contrib.auth.forms import UserCreationForm


class CategoryForm(forms.ModelForm):

    def __init__(self,*args,**kwargs): #constrector

        self.user=kwargs.pop("user")  #to remove user from dic otherwise it go to perent

        return super().__init__(*args,**kwargs)

    class Meta:           #modelform inherit they want a clss to add extra things(meta clas M upper case)

        model=Category    #which model form  category

        fields=["name","budget","image"]  #attribute list 

        widgets={
            "name":forms.TextInput(attrs={"class":"form-control mb-2"}),
            "budget":forms.NumberInput(attrs={"class":"form-control mb-2"}), 
            "image":forms.FileInput(attrs={"class":"form-control"}),
        }

        # form validation
            #is_valid work also clean method
        # overriding clean method consept

    def clean(self):

        self.cleaned_data=super().clean()#{"name":food":budget":45}

        budget_amount=int(self.cleaned_data.get("budget"))

        print(self.user,"inside cat form")

        if budget_amount<150:
              
            self.add_error("budget","minimum budget should be 150") #perameter field and massages

        category_name=self.cleaned_data.get("name")

        owner=self.user

        # if self.instance.pk
        # createblock
        if not self.instance.pk:
            
            print("updating..",self.instance.pk)

            is_exist=Category.objects.filter(name__iexact=category_name,owner=owner).exists()   #self -eth obj avdethe obj category

            if is_exist:                                                                        #instance-category

               self.add_error("name","category with this name already exist")
    
    # edit block

        else:

            is_exist=Category.objects.filter(name__iexact=category_name,owner=owner).exclude(pk=self.instance.pk).exists()

            if is_exist:

               self.add_error("name","category with this name already exist")

        return self.cleaned_data


      
class TransactionForm(forms.ModelForm):

    class Meta:

        model=Transactions

        fields=["title","amount","category_object","payment_method"]

        widgets={

            "title":forms.TextInput(attrs={"class":"form-control mb-2"}),
            "amount":forms.NumberInput(attrs={"class":"form-control mb-2"}),
            "category_object":forms.Select(attrs={"class":"form-control form-select mb-2"}),
            "payment_method":forms.Select(attrs={"class":"form-control form-select mb-2"}),

        }

        # modelform use while create and update otherwise normalform

     
class TransactonFilterForm(forms.Form): #forms pythonfile athile Form class inherit

    start_date=forms.DateField(widget=forms.DateInput(attrs={"type":"date","class":"form-control"}))

    end_date=forms.DateField(widget=forms.DateInput(attrs={"type":"date","class":"form-control"}))


class RegistrationForm(UserCreationForm):

    password1=forms.CharField(widget=forms.PasswordInput(attrs={"class":"form-control mb-2"}))
    password2=forms.CharField(widget=forms.PasswordInput(attrs={"class":"form-control mb-2"}))

    class Meta:

        model=User

        fields=["username","email","password1","password2"]        

        widgets={

            "username":forms.TextInput(attrs={"class":"form-control mb-2"}),
            "email":forms.TextInput(attrs={"class":"form-control mb-2"})

        }
                

class LogInform(forms.Form):

        username=forms.CharField(widget=forms.TextInput(attrs={"class":"form-control mb-3"})) 

        password=forms.CharField(widget=forms.PasswordInput(attrs={"class":"form-control mb-3"}))     

