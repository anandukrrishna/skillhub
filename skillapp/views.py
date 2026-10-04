from django.http import HttpResponse, request
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from .forms import *
from .models import *
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.core.mail import send_mail
from django.shortcuts import redirect
from django.contrib import messages

# your views are here.

# -----auth-----

@method_decorator(never_cache, name='dispatch')
class Login(View):

    def get(self, request):
        return render(request, 'auth/login.html')
    
    def post(self,request):
        username=request.POST.get('username')
        password=request.POST.get('password')
        print(username)
        print(password)
        try:
            obj = LoginTable.objects.get(username=username,password=password)
            request.session['user_id']=obj.id
            print(request.session['user_id'])

            if obj.usertype == 'admin':
                return HttpResponse('''<script>alert('Login Successfull');window.location='AdminHome'</script>''')
            elif obj.usertype == 'student':
                return HttpResponse('''<script>alert('Login Successfull');window.location='StudentHome'</script>''')
            elif obj.usertype == 'staff':
                return HttpResponse('''<script>alert('Login Successfull');window.location='StaffHome'</script>''')
            elif obj.usertype == 'company':
                return HttpResponse('''<script>alert('Login Successfull');window.location='CompanyHome'</script>''')
            else:
                return HttpResponse('''<script>alert('User Invalid');window.location='/'</script>''')
        except LoginTable.DoesNotExist:
            return HttpResponse('''<script>alert('Invalid Credentials');window.location='/'</script>''')
# ------------------------------------------------------------------------------------         
class Logout(View):

    def get(self, request):
        print('-----test print----------------')
        request.session.flush()  #remove session data
        return redirect('/')
# ------------------------------------------------------------------------------------         

class ForgetPassword(View):

    def get(self, request):
        return render(request, 'auth/forget_password.html')

    def post(self, request):
        email = request.POST.get('email')
        print("----------------------", email)
        if not email:
            messages.error(request, "Email is required.")
            return redirect('/ForgotPassword')
        # List of user tables to check
        user_tables = [StudentTable, StaffTable, CompanyTable]
        for table in user_tables:
            try:
                user = table.objects.get(email=email)
                login_obj = get_object_or_404(LoginTable, id=user.loginid.id)
                # Send email (Consider replacing this with a password reset link)
                send_mail(
                    'Password Recovery',
                    f'Your Account Password is: {login_obj.password}',
                    'anandukrishnavp88@gmail.com',
                    [email],
                )
                messages.success(request, f'Password sent to {email}.')
                return HttpResponse(
                    '''<script>alert('Mail sent successfully'); window.location="/";</script>'''
                )
            except table.DoesNotExist:
                continue  # Check the next table
        messages.error(request, "Invalid Email or Name. Please try again.")
        return HttpResponse('''<script>alert('Email not found'); window.location="/"</script>''')
# ------------------------------------------------------------------------------------   
class Register(View):

    def get(self, request):
        return render(request, 'auth/register.html')

# -----admin-----

@method_decorator(never_cache, name='dispatch')
class AdminHome(View):

    def get(self, request):
        if 'user_id' not in request.session:
            return redirect('/')
        return render(request, 'administration/home.html')
# ------------------------------------------------------------------------------------            
@method_decorator(never_cache, name='dispatch')
class AddDepartment(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        return render(request, 'administration/department_add.html')
    
    def post(self,request):
        d=Departmentform(request.POST)
        if d.is_valid():
            d.save()
            return redirect('/ManageDepartment')
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class ManageDepartment(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        c=DepartmentTable.objects.all()
        return render(request, 'administration/department_manage.html',{'department':c})
# ------------------------------------------------------------------------------------        
@method_decorator(never_cache, name='dispatch')
class ManageStudents(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        c=StudentTable.objects.all()
        return render(request, 'administration/student_manage.html',{'student':c})
# ------------------------------------------------------------------------------------      
class AcceptStudent(View):

    def get(self, request,id):
        c=StudentTable.objects.get(id=id)
        c.loginid.usertype="student"
        c.loginid.save()
        return redirect('/ManageStudents')
# ------------------------------------------------------------------------------------      
class RejectStudent(View):

    def get(self, request,id):
        c=StudentTable.objects.get(id=id)
        c.loginid.usertype="reject" 
        c.loginid.save()
        return redirect('/ManageStudents')
# ------------------------------------------------------------------------------------    
@method_decorator(never_cache, name='dispatch')
class AddStaff(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        c=DepartmentTable.objects.all()
        return render(request, 'administration/staff_add.html',{'department':c})
    
    def post(self,request):
        d=Staffform(request.POST,request.FILES)
        if d.is_valid():
            reg=d.save(commit=False)
            staff=LoginTable.objects.create(username=reg.email,password=request.POST['password'],usertype='staff')
            reg.loginid = staff
            reg.save()
            return redirect('/ManageStaff')
# ------------------------------------------------------------------------------------                   
@method_decorator(never_cache, name='dispatch')
class ManageStaff(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        c=StaffTable.objects.all()
        return render(request, 'administration/staff_manage.html',{'staff':c})
# ------------------------------------------------------------------------------------       
@method_decorator(never_cache, name='dispatch')
class EditStaff(View):

    def get(self, request, id):
        if 'user_id' not in request.session:
                    return redirect('/')
        staff = StaffTable.objects.get(id=id)
        department = DepartmentTable.objects.all()
        return render(request, 'administration/staff_edit.html', {
            'staff': staff,
            'department': department
        })
    
    def post(self,request,id):
        c=StaffTable.objects.get(id=id)
        d=Staffform(request.POST,request.FILES,instance=c)
        if d.is_valid():
            d.save()
            return redirect('/ManageStaff')   
# ------------------------------------------------------------------------------------          
class DeleteStaff(View):

    def get(self,request,id):
        c=StaffTable.objects.get(id=id)
        c.delete()
        return redirect('/ManageStaff')
# ------------------------------------------------------------------------------------        
@method_decorator(never_cache, name='dispatch')
class ManageCompany(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        c=CompanyTable.objects.all()
        return render(request, 'administration/company_manage.html',{'company':c})
# ------------------------------------------------------------------------------------     
class AcceptCompany(View):

    def get(self, request,id):
        c=CompanyTable.objects.get(id=id)
        c.loginid.usertype="company"
        c.loginid.save()
        return redirect('/ManageCompany')
# ------------------------------------------------------------------------------------       
class RejectCompany(View):

    def get(self, request,id):
        c=CompanyTable.objects.get(id=id)
        c.loginid.usertype="reject" 
        c.loginid.save()
        return redirect('/ManageCompany')
# ------------------------------------------------------------------------------------      
@method_decorator(never_cache, name='dispatch')
class AdminViewProjects(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        c=ProjectTable.objects.all()
        return render(request, 'administration/project_list.html',{'project':c})
# ------------------------------------------------------------------------------------          
@method_decorator(never_cache, name='dispatch')
class ViewComplaints(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        c=ComplaintTable.objects.all()
        return render(request, 'administration/complaint_list.html',{'complaint':c})
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class ReplyComplaint(View):

    def get(self, request,id):
        if 'user_id' not in request.session:
                    return redirect('/')
        c=ComplaintTable.objects.get(id=id)
        return render(request, 'administration/complaint_reply.html', {'complaint': c})
    
    def post(self,request,id):
        d=ComplaintTable.objects.get(id=id)
        c=Replyform(request.POST,instance=d)
        if c.is_valid():
            c.save()
            return redirect('/ViewComplaints', {'complaint': d})
# ------------------------------------------------------------------------------------   

# -----student-----

class StudentRegistration(View):

    def get(self, request):
        c=DepartmentTable.objects.all()
        return render(request, 'student/registration.html',{'department':c})
    
    def post(self,request):
        d=Studentform(request.POST,request.FILES)
        if d.is_valid():
            reg=d.save(commit=False)
            student=LoginTable.objects.create(username=reg.email,password=request.POST['password'],usertype='student')
            reg.loginid = student
            reg.save()
            return redirect('/')
# ------------------------------------------------------------------------------------ 
@method_decorator(never_cache, name='dispatch')
class StudentHome(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        if 'user_id' not in request.session:
                    return redirect('/')
        return render(request, 'student/home.html')
# ------------------------------------------------------------------------------------ 
@method_decorator(never_cache, name='dispatch')
class StudentViewProfile(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        c = StudentTable.objects.get(loginid__id=request.session['user_id'])
        return render(request, 'student/profile_view.html', {'student': c})
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class StudentUpdateProfile(View):

    def get(self, request, id):
        if 'user_id' not in request.session:
                    return redirect('/')
        student = StudentTable.objects.get(id=id)
        department = DepartmentTable.objects.all()
        return render(request, 'student/profile_update.html',{
            'student': student,
            'department':department
        })
    
    def post(self,request,id):
        c=StudentTable.objects.get(id=id)
        d=Studentform(request.POST,request.FILES,instance=c)
        login_obj = LoginTable.objects.get(id=c.loginid.id)
        if d.is_valid():
            login_obj.username=request.POST['email']
            login_obj.save()
            d.save()
            return redirect('/StudentViewProfile')
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class StudentChangePassword(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        return render(request, 'student/password_change.html')
    
    def post(self, request):
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        login = LoginTable.objects.get(id=request.session['user_id'])
        # Check current password
        if login.password != current_password:
            return HttpResponse("""
                <script>
                    alert('Current password is incorrect.');
                    window.location='/StudentChangePassword';
                </script>
            """)
        # Check new password and confirm password
        if new_password != confirm_password:
            return HttpResponse("""
                <script>
                    alert('New Password and Confirm Password do not match.');
                    window.location='/StudentChangePassword';
                </script>
            """)
        # Check if new password is same as current password
        if current_password == new_password:
            return HttpResponse("""
                <script>
                    alert('New password cannot be the same as the current password.');
                    window.location='/StudentChangePassword';
                </script>
            """)
        # Update password
        login.password = new_password
        login.save()

        return HttpResponse("""
            <script>
                alert('Password changed successfully.');
                window.location='/StudentViewProfile';
            </script>
        """)
# ------------------------------------------------------------------------------------ 
@method_decorator(never_cache, name='dispatch')
class AddProject(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        return render(request, 'student/project_add.html')
    
    def post(self,request):
        d=Projectform(request.POST,request.FILES)
        if d.is_valid():
            reg=d.save(commit=False)
            student=StudentTable.objects.get(loginid__id=request.session['user_id'])
            reg.studentid=student
            reg.status='Pending'
            reg.save()
            return redirect('/StudentManageProjects')
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class StudentManageProjects(View):

    def get(self, request):
        if 'user_id' not in request.session:
            return redirect('/')
        student = StudentTable.objects.get(loginid__id=request.session['user_id'])
        c = ProjectTable.objects.filter(studentid=student)
        return render(request, 'student/project_manage.html', {'project': c})
# ------------------------------------------------------------------------------------     
class DeleteProject(View):

    def get(self,request,id):
        c=ProjectTable.objects.get(id=id)
        c.delete()
        return redirect('/StudentManageProjects')   
# ----------------------------------------------------------------------------
@method_decorator(never_cache, name='dispatch')
class ViewCompanyRequests(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        student = StudentTable.objects.get(loginid__id=request.session['user_id'])
        requests = ConferenceRequestTable.objects.filter(projectid__studentid=student,status="Pending").order_by('-created_date')
        return render(request, 'student/company_requests.html', {'requests': requests})
# ------------------------------------------------------------------------------------     
@method_decorator(never_cache, name='dispatch')
class StudentConferenceHistory(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        student = StudentTable.objects.get(loginid__id=request.session['user_id'])
        requests = ConferenceRequestTable.objects.filter(projectid__studentid=student).order_by('-created_date')
        return render(request, 'student/conference_history.html', {'requests': requests})
# ------------------------------------------------------------------------------------   
class AcceptConferenceRequest(View):

    def get(self, request, id):
        obj = ConferenceRequestTable.objects.get(id=id)
        obj.status = "Accepted"
        obj.save()
        return redirect('/ViewCompanyRequests')
# ------------------------------------------------------------------------------------   
class RejectConferenceRequest(View):

    def get(self, request, id):
        obj = ConferenceRequestTable.objects.get(id=id)
        obj.status = "Rejected"
        obj.save()
        return redirect('/ViewCompanyRequests')
# ----------------------------------------------------------------------------
@method_decorator(never_cache, name='dispatch')
class StudentViewFeedback(View):

    def get(self, request):
        if 'user_id' not in request.session:
            return redirect('/')
        student = StudentTable.objects.get(loginid__id=request.session['user_id'])
        c = FeedbackTable.objects.filter(projectid__studentid=student)
        return render(request, 'student/feedback_view.html', {'feedback': c})
# ----------------------------------------------------------------------------
@method_decorator(never_cache, name='dispatch')
class StudentSendComplaint(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        student=StudentTable.objects.get(loginid__id=request.session['user_id'])
        c = ComplaintTable.objects.filter(studentid=student)
        return render(request, 'student/complaint_send.html',{'complaint':c})
    
    def post(self,request):
            d=Complaintform(request.POST)
            if d.is_valid():
                reg=d.save(commit=False) 
                student=StudentTable.objects.get(loginid__id=request.session['user_id'])
                reg.studentid=student
                reg.save()
                return redirect('/StudentSendComplaint')

# -----staff-----

@method_decorator(never_cache, name='dispatch')
class StaffHome(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        return render(request, 'staff/home.html')
# ------------------------------------------------------------------------------------ 
@method_decorator(never_cache, name='dispatch')
class StaffViewProfile(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        c=StaffTable.objects.get(loginid__id=request.session['user_id'])
        return render(request, 'staff/profile_view.html',{'staff':c})
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class StaffUpdateProfile(View):

    def get(self, request, id):
        if 'user_id' not in request.session:
                    return redirect('/')
        staff = StaffTable.objects.get(id=id)
        department = DepartmentTable.objects.all()
        return render(request, 'staff/profile_update.html',{
            'staff':staff,
            'department':department
        })
    
    def post(self,request, id):
        c=StaffTable.objects.get(id=id)
        d=Staffform(request.POST,request.FILES,instance=c)
        login_obj = LoginTable.objects.get(id=c.loginid.id)
        if d.is_valid():
            login_obj.username=request.POST['email']
            login_obj.save()
            d.save()
            return redirect('/StaffViewProfile')
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class StaffChangePassword(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        return render(request, 'staff/password_change.html')
    
    def post(self, request):
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        login = LoginTable.objects.get(id=request.session['user_id'])
        # Check current password
        if login.password != current_password:
            return HttpResponse("""
                <script>
                    alert('Current password is incorrect.');
                    window.location='/StaffChangePassword';
                </script>
            """)
        # Check new password and confirm password
        if new_password != confirm_password:
            return HttpResponse("""
                <script>
                    alert('New Password and Confirm Password do not match.');
                    window.location='/StaffChangePassword';
                </script>
            """)
        # Check if new password is same as current password
        if current_password == new_password:
            return HttpResponse("""
                <script>
                    alert('New password cannot be the same as the current password.');
                    window.location='/StaffChangePassword';
                </script>
            """)
        # Update password
        login.password = new_password
        login.save()
        return HttpResponse("""
            <script>
                alert('Password changed successfully.');
                window.location='/StaffViewProfile';
            </script>
        """)
# ------------------------------------------------------------------------------------ 
@method_decorator(never_cache, name='dispatch')
class StaffViewStudents(View):

    def get(self, request):
        if 'user_id' not in request.session:
            return redirect('/')
        staff = StaffTable.objects.get(loginid__id=request.session['user_id'])
        c = StudentTable.objects.filter(departmentid=staff.departmentid)
        return render(request, 'staff/student_list.html', {'student': c})
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class StaffViewStudentProjects(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        d=StaffTable.objects.get(loginid__id=request.session['user_id'])
        c=ProjectTable.objects.filter(studentid__departmentid =d.departmentid)
        return render(request, 'staff/project_list.html',{'project':c})
# ----------------------------------------------------------------------------
@method_decorator(never_cache, name='dispatch')
class VerifyStudentProject(View):

    def get(self, request, id):
        if 'user_id' not in request.session:
                    return redirect('/')
        c = ProjectTable.objects.get(id=id)
        return render(request, 'staff/project_verify.html',{'project':c})
# ------------------------------------------------------------------------------------      
class VerifyProject(View):

    def get(self, request,id):
        c=ProjectTable.objects.get(id=id)
        c.status="Verified"
        c.save()
        # return redirect('/VerifyStudentProject') option1
        return redirect('project_verify', id=id)
# ------------------------------------------------------------------------------------     
class RejectProject(View):

    def get(self, request,id):
        c=ProjectTable.objects.get(id=id)
        c.status="Rejected"
        c.save()
        # return redirect('/VerifyStudentProject') option2
        return redirect(f'/VerifyStudentProject/{id}')
# ----------------------------------------------------------------------------
@method_decorator(never_cache, name='dispatch')
class AddCreditPoints(View):

    def get(self, request,id):
        if 'user_id' not in request.session:
                    return redirect('/')
        c = ProjectTable.objects.get(id=id)
        return render(request, 'staff/project_credits.html',{'project':c})
    
    def post(self, request,id):
        print('-----test print-----',request.POST['credit'])
        d=ProjectTable.objects.get(id=id)
        d.credit=request.POST['credit']   
        d.save()
        return redirect('project_credits',id=id)
# ----------------------------------------------------------------------------  
@method_decorator(never_cache, name='dispatch')
class SendProjectFeedback(View):

    def get(self, request, id):
        if 'user_id' not in request.session:
                    return redirect('/')
        project = ProjectTable.objects.get(id=id)
        feedback_obj = FeedbackTable.objects.filter(projectid__id=project.id).first()
        if feedback_obj:
            return render(request, 'staff/feedback_send.html',{'project':project, 'feedback_obj': feedback_obj})
        else:
            return render(request, 'staff/feedback_send.html',{'project':project,})

    def post(self, request, id):
        d = Feedbackform(request.POST)
        if d.is_valid():
            reg = d.save(commit=False)
            project = ProjectTable.objects.get(id=id)
            reg.staffid = StaffTable.objects.get(loginid_id=request.session['user_id'])
            reg.projectid = project
            reg.save()
            return redirect(f'/SendProjectFeedback/{id}')
         
    # -----company-----

class CompanyRegistration(View):

    def get(self, request):
        return render(request, 'company/registration.html')
    
    def post(self,request):
        d=Companyform(request.POST,request.FILES)
        if d.is_valid():
            reg=d.save(commit=False)
            company=LoginTable.objects.create(username=reg.email,password=request.POST['password'],usertype='company')
            reg.loginid = company
            reg.save()
            return redirect('/')
# ----------------------------------------------------------------------------
@method_decorator(never_cache, name='dispatch')
class CompanyHome(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        return render(request, 'company/home.html')
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class CompanyViewProfile(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        c = CompanyTable.objects.get(loginid__id=request.session['user_id'])
        return render(request, 'company/profile_view.html',{'company':c})
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class CompanyUpdateProfile(View):

    def get(self, request,id):
        if 'user_id' not in request.session:
                    return redirect('/')
        company = CompanyTable.objects.get(id=id)
        return render(request, 'company/profile_update.html',{'company':company})
    
    def post(self,request,id):
        c=CompanyTable.objects.get(id=id)
        d=Companyform(request.POST,request.FILES,instance=c)
        login_obj = LoginTable.objects.get(id=c.loginid.id)
        if d.is_valid():
            login_obj.username=request.POST['email']
            login_obj.save()
            d.save()
            return redirect('/CompanyViewProfile')
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class CompanyChangePassword(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        return render(request, 'company/password_change.html')

    def post(self, request):
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        login = LoginTable.objects.get(id=request.session['user_id'])
        # Check current password
        if login.password != current_password:
            return HttpResponse("""
                <script>
                    alert('Current password is incorrect.');
                    window.location='/CompanyChangePassword';
                </script>
            """)
        # Check new password and confirm password
        if new_password != confirm_password:
            return HttpResponse("""
                <script>
                    alert('New Password and Confirm Password do not match.');
                    window.location='/CompanyChangePassword';
                </script>
            """)
        # Check if new password is same as current password
        if current_password == new_password:
            return HttpResponse("""
                <script>
                    alert('New password cannot be the same as the current password.');
                    window.location='/CompanyChangePassword';
                </script>
            """)
        # Update password
        login.password = new_password
        login.save()
        return HttpResponse("""
            <script>
                alert('Password changed successfully.');
                window.location='/CompanyViewProfile';
            </script>
        """)
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class CompanyViewProjects(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        company = CompanyTable.objects.get(loginid__id=request.session['user_id'])
        projects = ProjectTable.objects.filter(status='Verified')
        for project in projects:
            project.is_shortlisted = ShortlistTable.objects.filter(
                companyid=company,
                projectid=project,
                status="shortlisted"
            ).exists()
        return render(request, 'company/project_list.html', {'project': projects})
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class ManageShortlist(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        c=ShortlistTable.objects.filter(companyid__loginid__id=request.session['user_id'],status="shortlisted")
        return render(request, 'company/shortlist_manage.html',{'shortlisted':c})
# ------------------------------------------------------------------------------------   
class Shortlist(View):

    def post(self, request, id):
        obj1 = ProjectTable.objects.get(id=id)
        company = CompanyTable.objects.get(loginid__id=request.session['user_id'])
        # Check if this company has already shortlisted this project
        obj = ShortlistTable.objects.filter(
            companyid=company,
            projectid=obj1
        ).first()
        if obj:
            # Already exists, just update the status
            obj.status = "shortlisted"
            obj.save()
        else:
            # Create a new shortlist record
            obj = ShortlistTable()
            obj.status = "shortlisted"
            obj.projectid = obj1
            obj.companyid = company
            obj.save()

        return redirect('/ManageShortlist')
# ------------------------------------------------------------------------------------   
class DeleteShortlist(View):

    def get(self, request, id):
        shortlist = ShortlistTable.objects.get(id=id)
        shortlist.status = "Removed"
        shortlist.save(update_fields=["status"])
        return redirect('/ManageShortlist') 
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class CompanyConferenceHistory(View):

    def get(self, request):
        if 'user_id' not in request.session:
                    return redirect('/')
        company = CompanyTable.objects.get(loginid__id=request.session['user_id'])
        requests = ConferenceRequestTable.objects.filter(companyid=company).order_by('-created_date')
        return render(request, 'company/conference_history.html', {'requests': requests})
# ------------------------------------------------------------------------------------   
@method_decorator(never_cache, name='dispatch')
class SendConferenceRequest(View):

    def get(self, request, id):
        if 'user_id' not in request.session:
                    return redirect('/')
        project = ProjectTable.objects.get(id=id)
        return render(request, 'company/conference_request.html', {'project': project})

    def post(self, request, id):
        obj = ConferenceRequestTable()
        obj.companyid = CompanyTable.objects.get(loginid__id=request.session['user_id'])
        obj.projectid = ProjectTable.objects.get(id=id)
        obj.conferencename = request.POST['conference_name']
        obj.venue = request.POST['venue']
        obj.conference_date = request.POST['date']
        obj.message = request.POST['message']
        obj.status = "Pending"
        obj.save()
        return redirect('/ManageShortlist')

# //////////////////////////////////////// API /////////////////////////////////////////////////

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from skillapp.serializer import *

class LoginAPI(APIView):
     
     def post(self, request):
          response_dict = {}
          username = request.data.get('username')
          password = request.data.get('password')
          if not username or not password:
               response_dict['message'] = 'Username and password are required.'
               return Response(response_dict, status=status.HTTP_400_BAD_REQUEST)
          api_user = LoginTable.objects.filter(username=username, password=password).first()
          if not api_user:
                response_dict['message'] = 'Invalid username or password.'
                return Response(response_dict, status=status.HTTP_404_NOT_FOUND)
          else:
                response_dict['message'] = 'Login successful.'
                response_dict['loginid_id'] = api_user.id
                response_dict['usertype'] = api_user.usertype
                return Response(response_dict, status=status.HTTP_200_OK)
# ------------------------------------------------------------------------------------   
class RegisterStudentAPI(APIView):
     
     def post(self, request):
          Data_serializer = StudentSerializer(data=request.data)
          login_serializer = LoginSerializer(data=request.data)
          data_valid = Data_serializer.is_valid()
          login_valid = login_serializer.is_valid()
          if data_valid and login_valid:
                login_profile = login_serializer.save(usertype='student')
                Data_serializer.save(loginid=login_profile)
                return Response(Data_serializer.data, status=status.HTTP_201_CREATED)
          return Response({
               'login error_errors': login_serializer.errors if not login_valid else None,
                'student_errors': Data_serializer.errors if not data_valid else None
          }, status=status.HTTP_400_BAD_REQUEST
          )
# ------------------------------------------------------------------------------------   
class StudentViewProfileAPI(APIView):
        
        def get(self, request,id):
              d=StudentTable.objects.get(loginid__id=id)
              serializer=StudentSerializer(d)
              return Response(serializer.data,status=status.HTTP_200_OK)
# ------------------------------------------------------------------------------------   
class StudentUpdateProfileAPI(APIView):
        
        def get(self, request,id):
                d=StudentTable.objects.get(loginid__id=id)
                serializer=StudentSerializer(d)
                return Response(serializer.data,status=status.HTTP_200_OK)

        def post(self,request,id):
                c=StudentTable.objects.get(loginid__id=id)
                print("--------------", c)
                d=StudentSerializer(c, data=request.data)
                login_obj = LoginTable.objects.get(id=c.loginid.id)
                if d.is_valid():
                    login_obj.username=request.data['email']
                    login_obj.save()
                    d.save()
                    return Response(d.data,status=status.HTTP_200_OK)
# ------------------------------------------------------------------------------------   
class StudentChangePasswordAPI(APIView):
        
        def post(self, request,id):
                current_password = request.data.get('current_password')
                new_password = request.data.get('new_password')
                confirm_password = request.data.get('confirm_password')
                login = LoginTable.objects.get(id=id)
                # Check current password
                if login.password != current_password:
                    return Response({'message': 'your current password is wrong !'},
                                    status=status.HTTP_404_NOT_FOUND)
                # Check new password and confirm password
                if new_password != confirm_password:
                    return Response({'message': 'your new password is not confirmed well !'},
                                    status=status.HTTP_400_BAD_REQUEST)
                # Check if new password is same as current password
                if current_password == new_password:
                    return Response({'message': 'current password cant be the new password !'},
                                    status=status.HTTP_205_RESET_CONTENT)
                # Update password
                login.password = new_password
                login.save()
                return Response({'message': 'your password is changed successfully'},
                                status=status.HTTP_200_OK)
# ------------------------------------------------------------------------------------   
class StudentManageProjectsAPI(APIView):
        
        def get(self, request,id):
              d=ProjectTable.objects.filter(studentid__loginid__id=id)
              serializer=ProjectSerializer(d,many=True)
              return Response(serializer.data,status=status.HTTP_200_OK)
# ------------------------------------------------------------------------------------   
class AddProjectAPI(APIView):
      
      def post(self, request,id):
                  try:
                      student = StudentTable.objects.get(loginid__id=id)
                  except StudentTable.DoesNotExist:
                      return Response({'message': 'Student not found.'}, status=status.HTTP_404_NOT_FOUND)
                  data=request.data
                  serializer=ProjectSerializer(data=data)
                  if serializer.is_valid():
                      serializer.save(studentid=student)
                      return Response({'message': 'Project created successfully'}, status=status.HTTP_201_CREATED)
                  else:
                      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
# ------------------------------------------------------------------------------------   
class DeleteProjectAPI(APIView):
        
        def post(self, request,id):
            obj = ProjectTable.objects.get(id=id)
            obj.delete()
            return Response({'message': 'Project deleted successfully.'}, status=status.HTTP_200_OK)
# ------------------------------------------------------------------------------------   
class ViewCompanyRequestsAPI(APIView):
        
        def get(self, request,id):
              print("-----------------------", id)
              d=ConferenceRequestTable.objects.filter(projectid__studentid__loginid__id=id, status="Pending")
              print("-----------------------", d)
              serializer = ConferenceRequestSerializer(d, many=True)
              print("-----------------------", serializer.data)
              return Response(serializer.data, status=status.HTTP_200_OK)
# ------------------------------------------------------------------------------------   
class StudentConferenceHistoryAPI(APIView):
        
        def get(self, request,id):
              print("-----------------------", id)
              d=ConferenceRequestTable.objects.filter(projectid__studentid__loginid__id=id)
              print("-----------------------", d)
              serializer=ConferenceRequestSerializer(d,many=True)
              print("-----------------------", serializer.data)
              return Response(serializer.data,status=status.HTTP_200_OK)
# ------------------------------------------------------------------------------------   
class AcceptConferenceRequestAPI(APIView):

    def get(self, request, id):
        obj = ConferenceRequestTable.objects.get(id=id)
        obj.status = "Accepted"
        obj.save()
        return Response({'message': 'Conference request accepted.'}, status=status.HTTP_200_OK)
# ------------------------------------------------------------------------------------   
class RejectConferenceRequestAPI(APIView):

    def get(self, request, id):
        obj = ConferenceRequestTable.objects.get(id=id)
        obj.status = "Rejected"
        obj.save()
        return Response({'message': 'conference request rejected'},status=status.HTTP_200_OK)
# ------------------------------------------------------------------------------------   
class StudentViewFeedbackAPI(APIView):
        
        def get(self, request,id):
              d=FeedbackTable.objects.filter(projectid__studentid__loginid__id=id)
              serializer=FeedbackSerializer(d,many=True)
              return Response(serializer.data,status=status.HTTP_200_OK)
# ------------------------------------------------------------------------------------   
class StudentSendandViewComplaintAPI(APIView):
        
        def get(self, request,id):
              d=ComplaintTable.objects.filter(studentid__loginid__id=id)
              serializer=ComplaintSerializer(d,many=True)
              return Response(serializer.data,status=status.HTTP_200_OK)

        def post(self, request,id):
            try:
                student = StudentTable.objects.get(loginid__id=id)
            except StudentTable.DoesNotExist:
                return Response({'message': 'Student not found.'}, status=status.HTTP_404_NOT_FOUND)
            data=request.data
            print("-----------------",request.data.get('complaint'))
            print("-----------------",request.data)
            serializer=ComplaintSerializer(data=data)
            if serializer.is_valid():
                serializer.save(studentid=student)
                return Response({'message': 'Complaint submitted successfully.'}, status=status.HTTP_201_CREATED)
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
