from django.shortcuts import render, redirect
from django.contrib import messages, auth
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.contrib.auth import get_user_model, login, logout, authenticate
from django.core.mail import EmailMessage, send_mail

from django.template.loader import render_to_string


from .models import Contact, Withdrawals, Transaction, Balance, Address
user = get_user_model()

# Create your views here.

def home(request):
  return render(request, 'home.html')

def about(request):
  return render(request, 'about.html')

def faqs(request):
  return render(request, 'faqs.html')

@login_required(login_url='signin')
def dashboard(request):
  print(user.country)
  return render(request, 'dash/dashboard.html',)

def signin(request):
  if request.user.is_authenticated:
    return render(request, 'dash/dashboard.html')
  else:
    if request.method == 'POST':
      username = request.POST['email']
      password = request.POST['password']
      
      user = auth.authenticate(username=username, password=password)
          
      if user is not None:
        auth.login(request, user)
        # messages.success(request, 'You are now logged in')
        return redirect('dashboard')
      else:
        messages.error(request, 'Invalid Credentials')
        return redirect('signin')
    else:
        return render(request, 'signin.html')

def signup(request):
  if request.method == 'POST':
    first_name = request.POST['first_name']
    last_name = request.POST['last_name']
    country = request.POST['country']
    phone = request.POST['phone']
    username = request.POST['email']
    password = request.POST['password']
    password2 = request.POST['password2']
    
    if password == password2:
      if get_user_model().objects.filter(username=username).exists():
          messages.error(request, 'It seems you are already registered signin')
          return redirect('signin')
      else:
        user = get_user_model().objects.create_user(username=username, password=password, phone=phone, country=country, first_name=first_name, last_name=last_name)
        user.save()

        subject = "Welcome to Crypto Option Trade"
        from_email = settings.EMAIL_HOST_USER
        to = [username]

        html_message = render_to_string('email.html', {'first_name': first_name, 'last_name': last_name})
        message = EmailMessage(subject, html_message, from_email, to)
        message.content_subtype = 'html'
        message.send()
        
        return redirect('signin')
    else:
      messages.error(request, "Passwords do not Match")
      return redirect ('signup')
  else:
    return render(request, 'signup.html')


def signout(request):
  logout(request)
  return redirect(home)


# Contact Form
def support(request):
  if request.method == 'POST':
    name = request.POST['name']
    email = request.POST['email']
    subject = request.POST['subject']
    message = request.POST['message']

    contact = Contact(name=name, email=email, subject=subject, message=message)
    
    contact.save()

    return render(request, 'support.html')

  return render(request, 'support.html')

def tradetypes(request):
  return render(request, 'blog/trade-types.html')

def choosingtrades(request):
  return render(request, 'blog/choosing-trades.html')

def economiccalendar(request):
  return render(request, 'blog/economic-calendar.html')

def tradebonuses(request):
  return render(request, 'blog/trade-bonuses.html')

# Dashboard Pages
def deposit(request):
  return render(request, 'dash/deposit.html')


def funding(request):
  wallet = Address.objects.last()
  
  context = {
  'wallet': wallet
  }
  return render(request, 'dash/payment.html', context)


@login_required(login_url='signin')
def profile(request):
  if hasattr(request.user, "balance"):
    verified = request.user.balance.verified
    return render(request, 'dash/profile.html', {'verified': verified} )
    
  return render(request, 'dash/profile.html')


def support2(request):
  return render(request, 'dash/support.html')

@login_required(login_url='signin')
def verification(request):
  return render(request, 'dash/verification.html')

def withdraw(request):
  if request.method == 'POST':
    username = request.POST['username']
    amount = request.POST['amount']
    tag = request.POST['tag']

    if 'wpin' in request.POST:
      wpin = request.POST['wpin']
    else:
      wpin = ""
    if 'cdeposit' in request.POST:
      cdeposit = request.POST['cdeposit']
    else:
      cdeposit = ""
    
    
    # wpin = request.POST.get('wpin')
    # cdeposit = request.POST.get('cdeposit')
    address = request.POST['address'] 

    if int(amount) > request.user.balance.total:
      messages.error(request, 'Insufficient Balance')
      return redirect('withdraw')

    if request.user.balance.verified == False:
      messages.error(request, 'Your account is not Verified. Please Verify Account in Profile')
      return redirect('withdraw')
  
    info = Withdrawals(username=username, amount=amount, tag=tag, wpin=wpin, cdeposit=cdeposit, address=address)
    info.save()

    messages.success(request, "Processing Withdrawal")
    
    return render(request, 'dash/withdraw.html')
  return render(request, 'dash/withdraw.html')

def verification(request):
  return render(request, 'dash/verification.html')

def processing(request):
  return render(request, 'dash/processing.html')

def transaction(request):
  invest1 = Transaction.objects.filter(user=request.user)
  invests = invest1.order_by('sn')
  context = {
  'invests': invests
  }
  return render(request, 'dash/transaction.html', context)

def error_404(request, exception):
  return render(request, 'signup.html')
