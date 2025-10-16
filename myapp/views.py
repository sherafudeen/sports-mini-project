from django.shortcuts import render,HttpResponse,redirect,get_object_or_404
from .models import *
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth import authenticate
from datetime import date,datetime,timedelta
from django.contrib.auth import logout
from django.utils.timezone import now

# Create your views here.
today = date.today()


def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')


def user_login(request):
    return render(request,'login.html')


def registration(request):
    return render(request,'registration.html')


def login_action(request):
    u = request.POST.get("username")
    p = request.POST.get("password")
    obj = authenticate(username=u, password=p)

    if obj is not None:
        if obj.is_superuser == 1:
            # Admin
            request.session['aname'] = u
            request.session['slogid'] = obj.id
            return redirect('admin_home')
        else:
            # Invalid user for non-admin
            messages.add_message(request, messages.INFO, 'Invalid User.')
            return redirect('user_login')
    else:
        newp = p
        try:
            obj1 = Login.objects.get(username=u, password=newp)

            if obj1.Usertype == "player":
                # User
                if obj1.status == "Approved":
                    request.session['uname'] = u
                    request.session['slogid'] = obj1.login_id
                    return redirect('user_home')
                elif obj1.status == "Not Approved":
                    messages.add_message(request, messages.INFO, 'Waiting For Approval.')
                    return redirect('user_login')
                else:
                    messages.add_message(request, messages.INFO, 'Invalid User.')
                    return redirect('user_login')

            elif obj1.Usertype == "club":
                # club
                if obj1.status == "Approved":
                    request.session['cname'] = u
                    request.session['slogid'] = obj1.login_id
                    return redirect('club_home')
                elif obj1.status == "Not Approved":
                    messages.add_message(request, messages.INFO, 'Waiting For Approval.')
                    return redirect('user_login')
                else:
                    messages.add_message(request, messages.INFO, 'Invalid User.')
                    return redirect('user_login')

          

        except Login.DoesNotExist:
            messages.add_message(request, messages.INFO, 'Invalid User.')
            return redirect('user_login')
        


        
def user_action(request):
    username = request.POST.get("username")
    data = {
       'username_exists': Login.objects.filter(username=username).exists(),
       'error': "Username Already Exists"
    }

    if data["username_exists"] == False:
        # Register User
        tbl1 = Login()
        tbl1.username = username
        tbl1.password = request.POST.get("password")
        tbl1.Usertype = "user"
        tbl1.status = "Approved"
        tbl1.save()

        # Create UserRegister record
        obj = Login.objects.get(username=username, password=tbl1.password)
        u = UserRegister()
        u.login_id = obj.login_id
        u.name = request.POST.get("Name")
        u.phone = request.POST.get("phone")
        u.email = request.POST.get("Email")
        u.address = request.POST.get("Address")
        u.save()

        messages.add_message(request, messages.INFO, 'User Registered successfully.')
        return redirect('user_registration')
    else:
        messages.add_message(request, messages.INFO, 'Username already exists. Registration failed.')
        return redirect('user_registration')


def user_home(request):
    if 'uname' in request.session:
        data=UserRegister.objects.get(login_id= request.session['slogid'])
        request.session['user_id']=data.user_id
        return render(request,'player/index.html',{'data':data})
    else:
      return redirect('user_login') 
    
    

def club_action(request):
    username = request.POST.get("username")
    data = {
       'username_exists': Login.objects.filter(username=username).exists(),
       'error': "Username Already Exists"
    }

    if data["username_exists"] == False:
        # Register club
        tbl1 = Login()
        tbl1.username = username
        tbl1.password = request.POST.get("password")
        tbl1.Usertype = "club"
        tbl1.status = "Not Approved"  
        tbl1.save()

        obj = Login.objects.get(username=username, password=tbl1.password)
        s = ClubRegister()  
        s.login_id = obj.login_id
        s.name = request.POST.get("name")
        s.phone = request.POST.get("phone")
        s.email = request.POST.get("email")
        s.address = request.POST.get("address")
        s.save()

        messages.add_message(request, messages.INFO, 'Club registered successfully. Please wait for approval.')
        return redirect('registration')
    else:
        messages.add_message(request, messages.INFO, 'Username already exists. Registration failed.')
        return redirect('registration')
    
    
def club_home(request):
    if 'cname' in request.session:
        club_data = ClubRegister.objects.get(login_id=request.session['slogid'])
        return render(request, 'club/index.html', {'club_data': club_data})  
    else:
        return redirect('user_login') 
    

def admin_home(request):
    if 'aname' in request.session:
     return render(request,'Master/index.html')
    else:
      return redirect('user_login')
    

def common_logout(request):
    logout(request)
    request.session.delete()
    return redirect('user_login')





def club_request(request):
    if 'aname' in request.session:
        data=ClubRegister.objects.filter(login__status="Not Approved")
        return render(request,'master/club_rqs.html',{'data':data})
    else:
      return redirect('user_login')
    


def club_approve(request):
    if 'aname' in request.session:
    
        club = ClubRegister.objects.get(club_id=request.POST.get('club'))

        if request.method == 'POST':
            action = request.POST.get('action')

            if club.login:
                if action == 'approve':
                    club.login.status = 'Approved'  
                elif action == 'reject':
                    club.login.status = 'Rejected'  
                club.login.save()  
            club.save()  
            messages.add_message(request, messages.INFO, 'Updated Successfully')

            return redirect('club_request')  
    else:
        return redirect('user_login') 

def club_list(request):
    if 'aname' in request.session:
        data=ClubRegister.objects.filter(login__status="Approved")
        return render(request,'master/club_list.html',{'data':data})
    else:
      return redirect('user_login')
    
def add_tournament(request):
    if 'aname' not in request.session:
        return redirect('login') 

    if request.method == 'POST':
        event = Tournament()
        event.name = request.POST.get('name')
        event.description = request.POST.get('description')
        event.date = request.POST.get('date')
        event.time = request.POST.get('time')
        event.location = request.POST.get('location')  
        event.status = request.POST.get('status', 'scheduled')  
        event.amount = request.POST.get('amount', 0.00) 
        if Tournament.objects.filter(name__iexact=event.name).exists():
            messages.error(request, f"A tournament named '{event.name}' already exists.")
            return redirect('add_tournament')
        event.save()
        messages.add_message(request, messages.INFO, 'Tournament added  Successfully')
        return redirect('add_tournament')

  
    return render(request, 'master/add_tournament.html')

    

def tournament_list(request):
    if 'aname' in request.session:
        data=Tournament.objects.all()
        return render(request,'master/tournament_list.html',{'data':data})
    else:
      return redirect('user_login')
    
def delete_tournament(request):
    if 'aname' not in request.session:
        return redirect('user_login') 

    event =Tournament.objects.get(t_id=request.GET.get('t_id'))
    event.delete()
    messages.success(request, 'Deleted successfully..')
    return redirect('tournament_list') 

def edit_tournament(request):
    if 'aname' not in request.session:
        return redirect('user_login') 

    event=Tournament.objects.get(t_id=request.GET.get('t_id'))
    return render(request, 'master/edit_tournament.html',{'event':event})


def update_tournament(request):
    if 'aname' not in request.session:
        return redirect('user_login') 
    if request.method == 'POST':
        event =Tournament.objects.get(t_id=request.POST.get('t_id'))
        event.name = request.POST.get('name')
        event.description = request.POST.get('description')
        event.date = request.POST.get('date')
        event.time = request.POST.get('time')
        event.location = request.POST.get('location')  
        event.status = request.POST.get('status', 'scheduled')  
        event.amount = request.POST.get('amount', 0.00) 

       
        event.save()
        return redirect('tournament_list')

    
 

def feedback_view(request):
    if 'cname' in request.session:
        username = request.session['cname']
        try:
            club =ClubRegister.objects.get(login_id= request.session['slogid'])
        except ClubRegister.DoesNotExist:
            messages.error(request, 'User not found')
            return redirect('user_home')

        if request.method == 'POST':
            feedback_text = request.POST.get("feedback")
            if feedback_text:
                obj = Feedback()
                obj.feedback = feedback_text
                obj.date = now() 
                obj.club = club 
                obj.save()
                messages.success(request, 'Submitted successfully')
            else:
                messages.error(request, 'Feedback cannot be empty')
            return redirect('feedback_view')
        else:
            data = Feedback.objects.filter(club=club)
            return render(request, 'club/feedback.html', {'data': data})
   
    else:
        return redirect('club_home')
    

def feedback_admin(request):
    if 'aname' in request.session:
        data = Feedback.objects.all().order_by('-date')
        return render(request, 'master/feedback.html', {'data': data})
    else:
        return redirect('feedback_admin')

    

def reply(request):
    if 'aname' in request.session:
        if request.method == 'POST':
            fd_id = request.POST['fd_id']
            reply = request.POST['reply']
            Feedback.objects.filter(fd_id=fd_id).update(reply=reply)
            messages.success(request, 'Submitted successfully')
            return redirect('feedback_admin')
        else:
            return redirect('feedback_admin')
    else:
        return redirect('user_home')

def tournaments(request):
    if 'cname' in request.session:
        data=Tournament.objects.all()
        return render(request,'club/tournaments.html',{'data':data})
    else:
      return redirect('user_login')
    
def Players(request):
    if 'cname' in request.session:
        data=UserRegister.objects.filter(club=ClubRegister.objects.get(login_id=request.session['slogid']))
        return render(request,'club/players.html',{'data':data})
    else:
      return redirect('user_login')



def add_player(request):
    if 'cname' not in request.session:
        return redirect('user_login')  

    if request.method == 'POST':
        username = request.POST.get("username")
        club =ClubRegister.objects.get(login_id= request.session['slogid'])
        # Check if username already exists
        if not Login.objects.filter(username=username).exists():
            login = Login()
            login.username = username
            login.password = request.POST.get("password")  
            login.Usertype = "player"
            login.status = "Approved"
            login.save()

            login_instance = Login.objects.get(username=username)

            player = UserRegister()
            player.login_id = login_instance.login_id 
            player.name = request.POST.get("name")
            player.phone = request.POST.get("phone")
            player.email = request.POST.get("email")
            player.address = request.POST.get("address")
            player.club = club
            player.save()

            messages.success(request, 'Player registered successfully.')
            return redirect('add_player')
        else:
            messages.warning(request, 'Username already exists. Registration failed.')
            return redirect('add_player')

    return render(request, 'club/add_player.html')



def delete_player(request):
    if 'cname' not in request.session:
        return redirect('user_login') 

    player =Login.objects.get(login_id=request.GET.get('login_id'))
    player.delete()
    messages.success(request, 'Deleted successfully..')
    return redirect('Players') 


def profile(request):
    if 'uname' not in request.session:
        return redirect('user_login')

    if request.method == 'POST':
        try:
            obj = UserRegister.objects.get(user_id=request.POST.get("user"))
            obj.name = request.POST.get("name")
            obj.email = request.POST.get("email")
            obj.phone = request.POST.get("phone")
            obj.address = request.POST.get("address")
            obj.save()
            messages.success(request, 'Updated successfully..')
            return redirect('profile')
        except UserRegister.DoesNotExist:
            messages.error(request, 'User not found')
            return redirect('profile')

    data = UserRegister.objects.get(user_id=request.session['user_id'])
    return render(request, 'player/user_profile.html', {"data": data})


def book_page(request):
    if 'cname' not in request.session:
        return redirect('user_login') 
    if request.method == 'POST':
        t_id = request.POST.get('t_id')
        upi = request.POST.get('upi')
        event = Tournament.objects.get(t_id=t_id)
        
        club =ClubRegister.objects.get(login_id= request.session['slogid'])

        if Booking.objects.filter(tournament=event, club_id=request.session['slogid']).exists():
            messages.error(request, 'You have already booked this tournament.')
            return redirect('tournaments')

        obj = Booking()
        obj.tournament = event
        obj.booking_date = date.today()
        obj.club = club
        obj.upi = upi
        obj.save()

        messages.success(request, 'Booked successfully.')
        return redirect('tournaments')
    book =Tournament.objects.get(t_id=request.GET.get('t_id'))
    return render(request,'club/book.html',{'book':book}) 



def match_list(request):
    if 'cname' not in request.session:
        return redirect('user_login') 
    match=Booking.objects.filter(club=ClubRegister.objects.get(login_id=request.session['slogid']))
    return render(request,'club/match_list.html',{'match':match}) 



def match_list_player(request):
    if 'uname' not in request.session:
        return redirect('user_login') 

    user = UserRegister.objects.get(login_id=request.session['slogid'])

    # Filter bookings only for the user's club
    match = Booking.objects.filter(club=user.club).select_related('tournament')

    return render(request, 'player/match_list.html', {'match': match})


def team_list(request):
    if 'aname' not in request.session:
        return redirect('user_login') 
    teams=Booking.objects.all()
    return render(request,'master/participate_teams.html',{'bookings':teams})