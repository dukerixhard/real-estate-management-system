from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Listing
from .models import *
from client.models import Inquirie, Offer, PropertyBought
from django.contrib import messages
from django.core.mail import send_mail
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt




# Create your views here.
def SendOffer(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)

    context = {
        'listing': listing
    }

    return render(request, 'listings/sendoffer.html', context)


def BuyProperty(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)

    context = {
        'listing': listing
    }

    return render(request, 'listings/buyproperty.html', context)


def listing_list(request):
    listings = Listing.objects.all()

    # url = reverse('listings:properties')  # Use the correct view name 'home'

    context = {
        'listings': listings,
    }
    
    return render(request, 'listings/properties.html', context)

def Home(request):
    featured_listings = Listing.objects.filter(is_featured=True)[:4]
    for_sale_listings = Listing.objects.filter(saletype='for_sale')
    for_rent_listings = Listing.objects.filter(saletype='for_rent')


    context = {
        'featured_listings': featured_listings,
        'for_sale_listings': for_sale_listings,
        'for_rent_listings': for_rent_listings,
    }
    return render(request, 'listings/home.html', context)
    

def home(request):
    return render(request, 'listings/home.html')

def properties(request):
    # return render(request, 'listings/properties.html')

    listings = Listing.objects.order_by('-listdate')  # Retrieve listings and order by listdate in descending order
    context = {'listings': listings}  # Pass the ordered listings to the template context
    return render(request, 'listings/properties.html', context)


def get_listing(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)

    context = {
        'listing': listing
    }

    return render(request, 'listings/property.html', context)


def search(request):
    queryset_list = Listing.objects.order_by('-list_date')# gets listings ordered by listdate in descending order

    #query
    query = request.GET.get('query', '')
    if query:
        #Q allows to create complex queries using boolean operators like AND or OR(|)
        queryset_list = queryset_list.filter(
            Q(title__icontains=query) | Q(description__icontains=query) | Q(city__icontains=query) | Q(bedrooms__icontains=query) | Q(bathrooms__icontains=query) | Q(price__icontains=query)
        )

    # Category filtering
    # category = request.GET.get('category')
    # if category:
    #     if category == 'ALL':  # Handle 'ALL' category selection
    #         pass  # No additional filtering needed
    #     else:
    #         queryset_list = queryset_list.filter(saletype=category)

    #town/city
    city = request.GET.get('city')   
    if city:
        query_list = queryset_list.filter(city__iexact=city)

    #price
    price = request.GET.get('price')  
    if price:
        queryset_list = queryset_list.filter(price__lte=price) #lte lookup is less than or equal to the price

    #bedrooms
    bedrooms = request.GET.get('bedrooms')
    if bedrooms:
        queryset_list = queryset_list.filter(bedrooms__iexact=bedrooms)

    context = {
        'state_choices': city,
        'bedroom_choices': bedrooms,
        'price_choices': price,
        'listings': queryset_list,
        'values': request.GET,
        # 'category': category,  # Include selected category
        'query': query
    }

    return render(request, 'listings/search.html', context)


@csrf_exempt
def Inquiry(request, listing_id):
    if request.method == "POST":
        listing = request.POST['listing']
        name = request.POST['name']
        email = request.POST['email']
        mobile = request.POST.get('mobile', '')
        message = request.POST['message']
        user_id = request.POST['user_id']
        realtor_email = request.POST['realtor_email']

        # Check if user has made inquiry already:
        if request.user.is_authenticated:
            user_id = request.user.id
            has_contacted = Inquirie.objects.filter(listing_id=listing_id, user_id=user_id).exists()
            if has_contacted:
                messages.error(request, 'You have already made an inquiry for this listing.')
            else:
                contact = Inquirie(listing=listing, listing_id=listing_id, name=name, email=email, mobile=mobile, message=message, user_id=user_id)
                contact.save()

                # SEND EMAIL
                send_mail(
                    'Property Listing Inquiry',
                    'There has been an inquiry for ' + listing + '. Sign in to the admin panel for more information.',
                    'cloudstormrealestate@cloudstorm.com',
                    [realtor_email],
                    fail_silently=False
                )

                messages.success(request, 'Your request has been submitted. A realtor will get back to you soon.')

        return redirect('dashboard')

    return redirect('listings:details', listing_id=listing_id)


@csrf_exempt
def MakeOffer(request, listing_id):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == "POST":
        listing = request.POST['listing']
        name = request.POST['name']
        email = request.POST['email']
        price = request.POST['price']
        message = request.POST['message']
        user_id = request.POST['user_id']
        realtor_email = request.POST['realtor_email']

    contact_id = Offer(listing=listing, listing_id=listing_id, name=name, email=email, price=price, message=message, user_id=user_id)
    contact_id.save()
    
    # SEND EMAIL
    send_mail(
        'Property Listing Offer',
        'There has been an offer made for ' + listing + '. Sign in to the admin panel in order to negotiate that offer.',
        'cloudstormrealestate@cloudstorm.com',
        [realtor_email],
        fail_silently=False
    )

    messages.success(request, 'Your offer is being processed. A realtor will get back to you soon to negotiate the offer.')

    return redirect('dashboard')


@csrf_exempt
def PropertyBuy(request, listing_id):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == "POST":
        listing = request.POST['listing']
        name = request.POST['name']
        email = request.POST['email']
        # mobile = request.POST.get('mobile', '')
        price = request.POST['price']
        user_id = request.POST['user_id']
        realtor_email = request.POST['realtor_email']

    contact_id = PropertyBought(listing=listing, listing_id=listing_id, name=name, email=email, price=price, user_id=user_id)
    contact_id.save()
    
    # SEND EMAIL
    send_mail(
        'Property Bought',
        'This property named ' + listing + ' has been bought by ' + name + ' Sign in to the admin panel in order to authorize that payment.',
        'cloudstormrealestate@cloudstorm.com',
        [realtor_email],
        fail_silently=False
    )

    messages.success(request, 'Your payment is being processed. A realtor will get back to you soon to finalize the deal.')

    return redirect('dashboard')
