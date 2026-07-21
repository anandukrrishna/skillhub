from .models import *
from django.forms import ModelForm


class Departmentform(ModelForm):
    class Meta:
        model=DepartmentTable
        fields=['name']

class Staffform(ModelForm):
    class Meta:
        model = StaffTable
        fields = ['name','departmentid','qualification','email','phone','address','photo']

class Replyform(ModelForm):
    class Meta:
        model = ComplaintTable
        fields = ['reply']

class Studentform(ModelForm):
    class Meta:
        model = StudentTable
        fields = ['name','departmentid','dob','gender','email','phone','address','photo']

class Projectform(ModelForm):
    class Meta:
        model=ProjectTable
        fields=['studentid','name','description','file','credit']

class Complaintform(ModelForm):
    class Meta:
        model = ComplaintTable
        fields = ['complaint']

class Feedbackform(ModelForm):
    class Meta:
        model = FeedbackTable
        fields = ['feedback','rating','projectid']

class Companyform(ModelForm):
    class Meta:
        model = CompanyTable
        fields = ['name','website','location','email','phone','description','logo']

class ConferenceRequestform(ModelForm):
    class Meta:
        model = ConferenceRequestTable
        fields = ['conferencename','venue','conference_date','message']
  