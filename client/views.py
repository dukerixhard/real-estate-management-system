from django.shortcuts import render, redirect
from django.contrib import messages, auth
from django.contrib.auth import logout
from django.contrib.auth.models import User
from .models import Inquirie, Offer
from listings.views import Inquiry

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import MessageForm
from .models import Message
from django.core.mail import send_mail


# from django.contrib.auth import get_user_model

# def get_admin_user():
#     User = get_user_model()  # Get the User model
#     return User.objects.filter(is_superuser=True).first()  # Get the first superuser


# Create your views here.
def Register(request):
    if request.method == 'POST':
        # Get form values
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']

        # Check if passwords match
        if password == password2:
            # Check username
            if User.objects.filter(username=username).exists():
                messages.error(request, 'THIS USERNAME ALREADY EXISTS')
                return redirect('register')
            
            elif User.objects.filter(email=email).exists():
                messages.error(request, 'THIS EMAIL ALREADY EXISTS')
                return redirect('register')
            else:
                # Everything passed
                user = User.objects.create_user(username=username, password=password, email=email)
                # Login after register
                messages.success(request, 'YOU ARE NOW REGISTERED AND CAN LOG IN')
                return redirect('login')
        else:
            messages.error(request, 'PASSWORDS DO NOT MATCH')
            return redirect('register')
    else:
        return render(request, 'client/register.html')


        
def Login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            messages.success(request, 'YOU ARE NOW LOGGED IN')
            return redirect('/')
        else:
            messages.error(request, 'INVALID CREDENTIALS')
            return redirect('login')
    else:
        return render(request, 'client/login.html')


def Logout(request):
    logout(request)
    messages.success(request, 'YOU ARE NOW LOGGED OUT')
    return redirect('/')

def Dashboard(request):
    inquiry = Inquirie.objects.order_by('-contact_date').filter(user_id=request.user.id)

    context = {
        'contacts': inquiry,
    }
    return render(request, 'client/dashboard.html', context)

def ClientMessages(request):
    offer = Offer.objects.order_by('-contact_date').filter(user_id=request.user.id)

    context = {
        'contact_no': offer
    }
    return render(request, 'client/clientmessages.html', context)


@login_required
def CreateMessage(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.receiver = User.objects.get(is_staff=True)  # Get the first admin user
            message.save()
            messages.success(request, 'Your message has been sent!')

            # Option 1: Email notification to admin (uncomment to enable)
            admin_email = 'admin@example.com'  # Replace with your admin email
            send_mail(
                subject='New Message from User',
                message=f'A new message from {message.sender.username}:\n {message.body}',
                from_email='noreply@yourdomain.com',  # Replace with your email
                recipient_list=[admin_email],
            )

            return redirect('dashboard')  # Or redirect to a message list page
    else:
        form = MessageForm()
    return render(request, 'client/create_message.html', {'form': form})

@login_required
def MessageList(request):
    messages = Message.objects.filter(sender=request.user).order_by('-created_at')
    return render(request, 'client/message_list.html', {'messages': messages})

@login_required
def ReadMessage(request, message_id):
    message = Message.objects.get(pk=message_id)
    if message.sender != request.user and message.receiver != request.user:
        return redirect('message_list')  # Restrict access to authorized users
    message.is_read = True  # Mark message as read if not already
    message.save()
    return render(request, 'client/read_message.html', {'message': message})





# def send_message(request):
#     if request.method == 'POST':
#         form = MessageForm(request.POST)
#         if form.is_valid():
#             message = form.save(commit=False)
#             message.sender = request.user
#             # Set receiver as admin user (assuming you have a single admin)
#             message.receiver = get_admin_user()
#             message.save()
#             return redirect('inbox')  # Redirect to user inbox after sending
#     else:
#         form = MessageForm()
#     return render(request, 'client/send_message.html', {'form': form})


# def inbox(request):
#     received_messages = Message.objects.filter(receiver=request.user).order_by('-created_at')
#     context = {'messages': received_messages}
#     return render(request, 'client/inbox.html', context)


# def message_detail(request, message_id):
#     message = Message.objects.get(pk=message_id)
#     if message.receiver != request.user:
#         return redirect('inbox')  # Restrict access to user's messages only

#     if request.method == 'POST':
#         reply_form = MessageForm(request.POST)
#         if reply_form.is_valid():
#             reply = reply_form.save(commit=False)
#             reply.sender = request.user
#             reply.receiver = message.sender  # Reply to message sender (admin)
#             reply.subject = f"Re: {message.subject}"  # Add "Re:" prefix to reply subject
#             reply.replied_to = message  # Link this reply to the original message
#             reply.save()
#             return redirect('inbox')  # Redirect back to inbox after reply
#     else:
#         reply_form = MessageForm(initial={'body': ''})  # Pre-fill reply form with empty body
#     return render(request, 'message_detail.html', {'message': message, 'reply_form': reply_form})


# from django.shortcuts import render
# from .models import Message  # Assuming Message model is in the same app

# def inbox(request):
#     received_messages = Message.objects.filter(receiver=request.user).order_by('-created_at')
#     context = {'messages': received_messages}  # Create context dictionary
#     return render(request, 'client/inbox.html', context)  # Render the template

