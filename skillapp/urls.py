"""
URL configuration for skillhub project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from skillapp.views import *
from django.conf import settings
from django.conf.urls.static import static 

urlpatterns = [
    path('',Login.as_view(),name='login'),
    path('Logout',Logout.as_view(),name='logout'),
    path('ForgetPassword',ForgetPassword.as_view(),name='forget_password'),
    path('Register',Register.as_view(),name='register'),

    # -----admin-----
    
    path('AdminHome',AdminHome.as_view(),name='home'),
    # ----------------------------------------------------------------------------
    path('AddDepartment',AddDepartment.as_view(),name='department_add'),
    path('ManageDepartment',ManageDepartment.as_view(),name='department_manage'),
    # ----------------------------------------------------------------------------
    path('ManageStudents',ManageStudents.as_view(),name='student_manage'),
    path('AcceptStudent/<int:id>',AcceptStudent.as_view(),name='AcceptStudent'),
    path('RejectStudent/<int:id>',RejectStudent.as_view(),name='RejectStudent'),
    # ----------------------------------------------------------------------------
    path('AddStaff',AddStaff.as_view(),name='staff_add'),
    path('ManageStaff',ManageStaff.as_view(),name='staff_manage'),
    path('EditStaff/<int:id>',EditStaff.as_view(),name='staff_edit'),
    path('DeleteStaff/<int:id>',DeleteStaff.as_view(),name='DeleteStaff'),
    # ----------------------------------------------------------------------------
    path('ManageCompany',ManageCompany.as_view(),name='company_manage'),
    path('AcceptCompany/<int:id>',AcceptCompany.as_view(),name='AcceptCompany'),
    path('RejectCompany/<int:id>',RejectCompany.as_view(),name='RejectCompany'),
    # ----------------------------------------------------------------------------
    path('AdminViewProjects',AdminViewProjects.as_view(),name='project_list'),
    # ----------------------------------------------------------------------------
    path('ViewComplaints',ViewComplaints.as_view(),name='complaint_list'),
    path('ReplyComplaint/<int:id>',ReplyComplaint.as_view(),name='complaint_reply'),
    
    # -----student-----

    path('StudentRegistration',StudentRegistration.as_view(),name='registration'),
    # ----------------------------------------------------------------------------
    path('StudentHome',StudentHome.as_view(),name='home'),
    # ----------------------------------------------------------------------------
    path('StudentViewProfile',StudentViewProfile.as_view(),name='profile_view'),
    path('StudentUpdateProfile/<int:id>',StudentUpdateProfile.as_view(),name='profile_update'),
    path('StudentChangePassword',StudentChangePassword.as_view(),name='password_change'),
    # ----------------------------------------------------------------------------
    path('AddProject',AddProject.as_view(),name='project_add'),
    path('StudentManageProjects',StudentManageProjects.as_view(),name='project_manage'),
    path('DeleteProject/<int:id>',DeleteProject.as_view(),name='DeleteProject'),
    # ----------------------------------------------------------------------------
    path('ViewCompanyRequests',ViewCompanyRequests.as_view(),name='company_requests'),
    path('AcceptConferenceRequest/<int:id>', AcceptConferenceRequest.as_view()),
    path('RejectConferenceRequest/<int:id>', RejectConferenceRequest.as_view()),
    path('StudentConferenceHistory',StudentConferenceHistory.as_view(),name='conference_history'),
    # ----------------------------------------------------------------------------
    path('StudentViewFeedback',StudentViewFeedback.as_view(),name='feedback_view'),
    # ----------------------------------------------------------------------------
    path('StudentSendComplaint',StudentSendComplaint.as_view(),name='complaint_send'),

    # -----staff-----

    path('StaffHome',StaffHome.as_view(),name='home'),
    # ----------------------------------------------------------------------------
    path('StaffViewProfile',StaffViewProfile.as_view(),name='profile_view'),
    path('StaffUpdateProfile/<int:id>',StaffUpdateProfile.as_view(),name='profile_update'),
    path('StaffChangePassword',StaffChangePassword.as_view(),name='password_change'),
    # ----------------------------------------------------------------------------
    path('StaffViewStudents',StaffViewStudents.as_view(),name='student_list'),
    path('StaffViewStudentProjects',StaffViewStudentProjects.as_view(),name='project_list'),
    # ----------------------------------------------------------------------------
    path('VerifyStudentProject/<int:id>',VerifyStudentProject.as_view(),name='project_verify'),
    path('VerifyProject/<int:id>',VerifyProject.as_view(),name='VerifyProject'),
    path('RejectProject/<int:id>',RejectProject.as_view(),name='RejectProject'),
    # ----------------------------------------------------------------------------
    path('AddCreditPoints/<int:id>',AddCreditPoints.as_view(),name='project_credits'),
    path('SendProjectFeedback/<int:id>',SendProjectFeedback.as_view(),name='feedback_send'),

    # -----company-----

    path('CompanyRegistration',CompanyRegistration.as_view(),name='registration'),
    # ----------------------------------------------------------------------------
    path('CompanyHome',CompanyHome.as_view(),name='home'),
    # ----------------------------------------------------------------------------
    path('CompanyViewProfile',CompanyViewProfile.as_view(),name='profile_view'),
    path('CompanyUpdateProfile/<int:id>',CompanyUpdateProfile.as_view(),name='profile_update'),
    # ----------------------------------------------------------------------------
    path('CompanyChangePassword',CompanyChangePassword.as_view(),name='password_change'),
    # ----------------------------------------------------------------------------
    path('CompanyViewProjects',CompanyViewProjects.as_view(),name='project_list'),
     # ----------------------------------------------------------------------------
    path('Shortlist/<int:id>',Shortlist.as_view(),name='Shortlist'),
    path('ManageShortlist',ManageShortlist.as_view(),name='shortlist_manage'),
    path('DeleteShortlist/<int:id>',DeleteShortlist.as_view(),name='DeleteShortlist'),
    # ----------------------------------------------------------------------------
    path('SendConferenceRequest/<int:id>',SendConferenceRequest.as_view(),name='conference_request'),
    # ----------------------------------------------------------------------------
    path('CompanyConferenceHistory',CompanyConferenceHistory.as_view(),name='conference_history'),

    # -----api-----
    path('LoginAPI', LoginAPI.as_view(), name='login_api'),
    path('RegisterStudentAPI', RegisterStudentAPI.as_view(), name='register_student_api'),
    path('StudentViewProfileAPI/<int:id>', StudentViewProfileAPI.as_view(), name='student_profile_api'),
    path('StudentUpdateProfileAPI/<int:id>',StudentUpdateProfileAPI.as_view(),name='student_update_profile_api'),
    path('StudentChangePasswordAPI/<int:id>',StudentChangePasswordAPI.as_view(),name='student_change_password_api'),
    path('StudentManageProjectsAPI/<int:id>', StudentManageProjectsAPI.as_view(), name='student_projects_api'),
    path('AddProjectAPI/<int:id>', AddProjectAPI.as_view(), name='add_project_api'),
    path('DeleteProjectAPI/<int:id>',DeleteProjectAPI.as_view(),name='delete_project_api'),
    path('ViewCompanyRequestsAPI/<int:id>', ViewCompanyRequestsAPI.as_view(), name='student_company_requests_api'),
    path('AcceptConferenceRequestAPI/<int:id>',AcceptConferenceRequestAPI.as_view(),name='accept_conference_api'),
    path('RejectConferenceRequestAPI/<int:id>',RejectConferenceRequestAPI.as_view(),name='reject_conference_api'),
    path('StudentConferenceHistory/<int:id>', StudentConferenceHistoryAPI.as_view(), name='student_conference_history_api'),
    path('StudentViewFeedbackAPI/<int:id>', StudentViewFeedbackAPI.as_view(), name='student_feedback_api'),
    path('StudentSendandViewComplaintAPI/<int:id>', StudentSendandViewComplaintAPI.as_view(), name='student_complaint_api'),
   

]
