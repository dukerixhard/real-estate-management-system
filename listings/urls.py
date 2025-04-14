from django.urls import path
from . import views

app_name = 'listings'

urlpatterns = [
    path('', views.Home, name='home'),
    path('properties/', views.listing_list, name='properties'),
    path('inquiry/<int:listing_id>/', views.Inquiry, name='inquiry'),
    path('makeoffer/<int:listing_id>/', views.MakeOffer, name='makeoffer'),
    path('property/<int:listing_id>/', views.get_listing, name='details'),
    path('search/', views.search, name='search'),
    path('sendoffer/<int:listing_id>/', views.SendOffer, name='sendoffer'),
    path('buyproperty/<int:listing_id>/', views.BuyProperty, name='buyproperty'),
    path('propertybuy/<int:listing_id>/', views.PropertyBuy, name='propertybuy'),
]



