from django.shortcuts import render, redirect
from .models import Food,Box ,BoxState
from django.contrib.auth import get_user_model

from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.hashers import make_password,check_password
from django.contrib.auth.decorators import login_required
User=get_user_model()

def SignUpView(request):
    error=None
    if request.method == 'POST':

        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        
        if User.objects.filter(email=email).exists():
            error='you already have an account please log in.'
            
            
        elif len(password)<8:
            error='please choose an stronger password.'

        elif password != confirm_password:
            error= 'plase check passwords be same.'
        else:
            user=User.objects.create_user(email=email,username=username,password=password)
            login(request, user)
            return redirect('food')
            

    return render(request,'app/signup.html',{'error':error})

def LogInView(request):
    
    error=None
    if request.method == 'POST':
        email=request.POST.get('email')
        password=request.POST.get('password')
        user=User.objects.filter(email=email).first()
        
        
        
        if not User.objects.filter(email=email).exists():
            error='User does not exists. pleast sign up.'
        elif check_password(password,user.password) is False:
            error='Wrong password'
        else:
            
            login(request, user)
            return redirect('food')
    
    return render(request, 'app/login.html',{'error':error})

@login_required(login_url='login')
def FoodView(request):
    context=[]
    
    select_food=None
    foods=Food.objects.all()
    user=request.user
    box=Box.objects.filter(user=user)

    search_food=request.GET.get('search_food')
    if search_food !='' and search_food is not None:
        foods=Food.objects.filter(name__icontains=search_food)
    

    if request.method == 'POST':
        food_name=request.POST.get('food_name')
        

        select_food=Food.objects.filter(name=food_name).first()
        
        for b in box:
            box_foods=b.food.all()
            if select_food in box_foods:
                context.append(b)


       
       
        add_box=request.POST.get('add_box')
        box_name=request.POST.get('box_name')
        food_amount=request.POST.get('food_amount')

        

        

        if add_box != '' and add_box is not None:
            data={select_food.name : food_amount}
            new_box=Box.objects.create(user=user,name=add_box,amount=data)
            new_box.food.add(select_food)
            
            return redirect('food')
        elif Box.objects.filter(user=user).exists() and box_name is not None:
            
            select_box=Box.objects.filter(name=box_name,user=user).first()
            former_data=select_box.amount if select_box.amount is not None else {}

            former_data[select_food.name] = food_amount

            select_box.amount=former_data
            select_box.save()

            select_box.food.add(select_food)
            return redirect('food')


    return render(request, 'app/food.html',{'foods':foods,'box':box ,'select_food':search_food,'context':context})
        
def BoxView(request):
    constent={}
    c=None
    

    user=request.user
    boxes=Box.objects.filter(user=user)
    

    for box in boxes:
        
        
        total_collories=0
        total_carbohidrath=0
        total_fat=0
        total_protein=0
        for food in box.food.all():
            amount = box.amount.get(food.name, 0)  
            base=food.base
            amount_number=float(amount)
            c=amount_number/base
            constent[(box.id , food.name )] =(food.calories * c , food.fat * c , food.protein * c , food.carb * c)
            
            total_collories+=food.calories*c
            total_carbohidrath +=food.carb*c
            total_fat +=food.fat*c
            total_protein += food.protein*c
            
        if not BoxState.objects.filter(box=box,user=user).exists():
            BoxState.objects.create(
                                    user=user,
                                    box=box ,
                                    calories=total_collories ,
                                    fat=total_fat ,
                                    carb=total_carbohidrath ,
                                    protein=total_protein) 
        else:
            BoxState.objects.filter(box=box,user=user).update(
                                                    calories=total_collories,
                                                    fat=total_fat,
                                                    carb=total_carbohidrath,
                                                    protein=total_protein)
                                                    
    total_box=BoxState.objects.filter(user=user)

    if request.method == 'POST':

        food_id=request.POST.get('food_id')
        food_box_id=request.POST.get('food_box_id')
        box_id=request.POST.get('box_id')

        if food_id!='' and food_box_id!='' and food_id is not None and food_box_id is not None:
            delete_food=Food.objects.filter(id=food_id).first()
            target_box=Box.objects.filter(id=food_box_id).first()
            target_box.food.remove(delete_food)

            if delete_food.name in target_box.amount:
                del target_box.amount[delete_food.name]
                target_box.save()


            return redirect('box')
        

        if box_id!='' and box_id is not None:
            delete_box=Box.objects.filter(id=box_id).first()
            delete_box.delete()
            return redirect('box')
        

    return render(request,'app/box.html' , {'boxes':boxes,'total_box':total_box, 'constent':constent})

        
        
def LogOutView(request):
    user=reques.user
    if  request.user.is_authenticated:
        logout(request)
        return redirect('login')
     


    
 


    
    


    
