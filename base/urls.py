from django.urls import path
from . import views

urlpatterns = [
  path('', views.home, name ='home'),
  path('about/', views.about, name='about'),
  path('faqs/', views.faqs, name='faqs'),
  path('signin/', views.signin, name='signin'),
  path('signup/', views.signup, name='signup'),
  path('signout/', views.signout, name='signout'),
  path('support/', views.support, name='support'),
  path('trade-types/', views.tradetypes, name='trade-types'),
  path('choosing-trades/', views.choosingtrades, name='choosing-trades'),
  path('economic-calendar/', views.economiccalendar, name='economic-calendar'),
  path('trade-bonuses/', views.tradebonuses, name='trade-bonuses'),
  path('dashboard/', views.dashboard, name='dashboard'),
  path('account/deposit/', views.deposit, name='deposit'),
  path('account/profile/', views.profile, name='profile'),
  path('account/support/', views.support2, name='support2'),
  path('account/withdraw/', views.withdraw, name='withdraw'),
  path('account/transaction/', views.transaction, name='transaction'),
  path('account/verification/', views.verification, name='verification'),
  path('account/funding/', views.funding, name='funding'),
  path('account/processing/', views.processing, name='processing'),
]

