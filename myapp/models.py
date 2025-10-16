from django.db import models


# Login Model 
class Login(models.Model):
    login_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=50)
    password = models.TextField()
    Usertype = models.CharField(max_length=50)
    status = models.CharField(max_length=50)

    class Meta:
        db_table = 'tbl_login'
        
   
class ClubRegister(models.Model):
    club_id = models.AutoField(primary_key=True)
    login = models.ForeignKey(Login, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    phone = models.BigIntegerField(null=True)
    email = models.EmailField(max_length=50)
    address = models.TextField()

    class Meta:
        db_table = 'tbl_club'





class UserRegister(models.Model):
    user_id = models.AutoField(primary_key=True)
    login = models.ForeignKey('Login', on_delete=models.CASCADE)  
    name = models.CharField(max_length=50)
    phone = models.CharField(max_length=15, null=True, blank=True) 
    email = models.EmailField(max_length=50) 
    club = models.ForeignKey('ClubRegister', on_delete=models.CASCADE) 
    address = models.TextField()

    class Meta:
        db_table = 'tbl_player'





class Tournament(models.Model):
    t_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)  
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=50)
    status = models.CharField(max_length=50, default='scheduled')  
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'tbl_tournament'



class Booking(models.Model):
    booking_id = models.AutoField(primary_key=True)
    booking_date = models.DateTimeField(auto_now_add=True)
    club = models.ForeignKey('ClubRegister', on_delete=models.CASCADE)  
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE)  
    upi = models.CharField(max_length=256, null=True, blank=True) 

    class Meta:
        db_table = 'tbl_booking'



class Feedback(models.Model):
    fd_id = models.AutoField(primary_key=True)
    club = models.ForeignKey(ClubRegister, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    feedback = models.TextField()
    reply = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'tbl_feedback'