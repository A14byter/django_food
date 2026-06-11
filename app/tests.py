import pytest
from django.contrib.auth.models import User
from django.urls import reverse
from app.models import Food ,Box

@pytest.mark.django_db
def test_login_view(client):
    user=User.objects.create_user(username='username',password='pass123', email='str@gmail.com')

    client.login(username='username',password='pass123')

    response=client.get(reverse('login') ,follow=False)
    assert response.status_code == 200
    
@pytest.mark.django_db
def test_signup_view(client):
    user =User.objects.create_user(username='tester',email='test@gmail.com',password='tester1111')

    data= {'username':'tester',
            'email':'test@gmail.com',
            'password':'tester',
            'confirm_password':'tester',
            }

    response=client.post(reverse('signup'),data=data,follow=False)

    assert response.status_code ==200
    content= str(response.content)
    assert 'you already have an account please log in.'  in content 


@pytest.mark.django_db
def test_login_view_redirect(client):
    user=User.objects.create_user(username='tester',email='tester@gmail.com',password='password')
    data={'email':'tester@gmail.com',
          'password':'password1',}

    response=client.post(reverse('login'),data=data ,follow=False)
    assert response.status_code == 200
    content= str(response.content)
    assert 'Wrong password' in content
    

@pytest.mark.django_db
def test_non_authenticated_user_home_view(client):
    user=User.objects.create_user(username='tester',email='tester@gmail.com',password='password')
    client.login(username='tester',password='password')

    response=client.post(reverse('food'),follow=False)
    assert response.status_code ==200

@pytest.mark.django_db
def test_add_food_view(client):
    user=User.objects.create_user(username='tester',email='tester@gmail.com', password='password')
    client.login(username=user.username , password='password')
    
    Food.objects.create(name='red meat', describation='something', image='/media/',calories='199',carb='322',protein='81',fat='233',base='188')
    data={
        'food_name':'red meat',
        'add_box':'lunch',
        'food_amount':'200',
    }
    response=client.post(reverse('food'), data=data ,follow=False)
    assert response.status_code ==302
    assert response.url == reverse('food')
    assert Box.objects.filter(name='lunch',user=user).exists()
    


