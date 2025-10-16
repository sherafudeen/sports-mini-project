

from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name="index"),
    path('index/',views.index,name="index"),
    path('about/',views.about,name="about"),
    path("user_login/",views.user_login,name="user_login"),
    path("registration/",views.registration,name="registration"),
    path("login_action/",views.login_action,name="login_action"),
    path("user_action/",views.user_action,name="user_action"),
    path("admin_home/",views.admin_home,name="admin_home"),
    path("user_home/",views.user_home,name="user_home"),
    path("club_action/",views.club_action,name="club_action"),
    path("club_home/",views.club_home,name="club_home"),
    path("common_logout/",views.common_logout,name="common_logout"),

    path("club_request/",views.club_request,name="club_request"),
    path("club_approve/",views.club_approve,name="club_approve"),
    path("club_list/",views.club_list,name="club_list"),
    path("add_tournament/",views.add_tournament,name="add_tournament"),
    path("tournament_list/",views.tournament_list,name="tournament_list"),
    path("delete_tournament/",views.delete_tournament,name="delete_tournament"),
    path("edit_tournament/",views.edit_tournament,name="edit_tournament"),
    path("update_tournament/",views.update_tournament,name="update_tournament"),

    path("feedback_view/",views.feedback_view,name="feedback_view"),
    path("feedback_admin/",views.feedback_admin,name="feedback_admin"),
    path("reply/",views.reply,name="reply"),
    path("tournaments/",views.tournaments,name="tournaments"),
    path("Players/",views.Players,name="Players"),
    path("add_player/",views.add_player,name="add_player"),
    path("delete_player/",views.delete_player,name="delete_player"),
    path("profile/",views.profile,name="profile"),
    path("book_page/",views.book_page,name="book_page"),
    path("match_list/",views.match_list,name="match_list"),
    path("match_list_player/",views.match_list_player,name="match_list_player"),
    path("team_list/",views.team_list,name="team_list"),


    
]

 