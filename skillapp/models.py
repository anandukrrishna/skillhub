from django.db import models

# your models are here.

# -----auth-----

class LoginTable(models.Model):
    username=models.CharField(max_length=30, blank=True, null=True)
    password=models.CharField(max_length=20, blank=True, null=True)
    usertype=models.CharField(max_length=20, blank=True, null=True)

# -----admin-----

class DepartmentTable(models.Model):
    name=models.CharField(max_length=100, blank=True, null=True)

# -----student-----

class StudentTable(models.Model):
    loginid=models.ForeignKey(LoginTable, on_delete=models.CASCADE,null=True,blank=True)
    name=models.CharField(max_length=100, blank=True, null=True)
    departmentid=models.ForeignKey(DepartmentTable, on_delete=models.CASCADE,null=True,blank=True)
    dob=models.DateField(blank=True, null=True)
    gender=models.CharField(max_length=20, blank=True, null=True)
    email=models.EmailField(max_length=100, blank=True, null=True)
    phone=models.CharField(max_length=15, blank=True, null=True)
    address=models.CharField(max_length=100 , blank=True, null=True)
    photo=models.ImageField(upload_to='student_photos/',blank=True, null=True)

# -----staff-----

class StaffTable(models.Model):
    loginid=models.ForeignKey(LoginTable, on_delete=models.CASCADE,null=True,blank=True)
    name=models.CharField(max_length=100, blank=True, null=True)
    departmentid=models.ForeignKey(DepartmentTable, on_delete=models.CASCADE,null=True,blank=True)
    qualification=models.CharField(max_length=100, blank=True, null=True)
    email=models.CharField(max_length=100, blank=True, null=True)
    phone=models.IntegerField(blank=True, null=True)
    address=models.CharField(max_length=100 , blank=True, null=True)
    photo=models.FileField(upload_to='staff_photos/',blank=True, null=True)

# -----company-----

class CompanyTable(models.Model):
    loginid=models.ForeignKey(LoginTable, on_delete=models.CASCADE,null=True,blank=True)
    name=models.CharField(max_length=100, blank=True, null=True)
    email=models.EmailField(max_length=100, blank=True, null=True)
    phone=models.IntegerField(blank=True, null=True)
    website=models.URLField(max_length=200, blank=True, null=True)
    location=models.CharField(max_length=100, blank=True, null=True)
    description=models.CharField(max_length=100, blank=True, null=True)
    logo=models.ImageField(upload_to='company_logos/',blank=True, null=True)

# -----project-----

class ProjectTable(models.Model):
    studentid=models.ForeignKey(StudentTable, on_delete=models.CASCADE,null=True,blank=True)
    name=models.CharField(max_length=100, blank=True, null=True)
    description=models.CharField(max_length=1000, blank=True, null=True)
    date=models.DateField(auto_now=True,blank=True, null=True)
    file=models.FileField(upload_to='project_files/',blank=True, null=True)
    status=models.CharField(max_length=20,blank=True,null=True) #  default='pending'
    credit=models.CharField(max_length=10,blank=True,null=True,default='pending')

# -----complaint-----

class ComplaintTable(models.Model):
    studentid=models.ForeignKey(StudentTable, on_delete=models.CASCADE)
    complaint=models.CharField(max_length=100, blank=True, null=True)
    reply=models.CharField(max_length=100, blank=True, null=True)
    date=models.DateField(auto_now=True,blank=True, null=True)

# -----feedback-----

class FeedbackTable(models.Model):
    staffid=models.ForeignKey(StaffTable, on_delete=models.CASCADE,blank=True, null=True)
    projectid=models.ForeignKey(ProjectTable, on_delete=models.CASCADE,blank=True, null=True)
    feedback=models.CharField(max_length=200, blank=True, null=True)
    rating=models.CharField(max_length=100, blank=True, null=True)
    date=models.DateField(auto_now=True,blank=True, null=True)

# -----shortlist-----

class ShortlistTable(models.Model):
    companyid=models.ForeignKey(CompanyTable, on_delete=models.CASCADE,blank=True, null=True)
    projectid=models.ForeignKey(ProjectTable, on_delete=models.CASCADE,blank=True, null=True)
    status=models.CharField(max_length=20,blank=True,null=True ,default="pending")
    date=models.DateField(auto_now=True,blank=True, null=True)

# -----conferencer request-----

class ConferenceRequestTable(models.Model):
    companyid = models.ForeignKey(CompanyTable, on_delete=models.CASCADE,blank=True, null=True)
    projectid = models.ForeignKey(ProjectTable, on_delete=models.CASCADE,blank=True, null=True)
    conferencename = models.CharField(max_length=100,blank=True, null=True)
    venue = models.CharField(max_length=100,blank=True, null=True)
    conference_date = models.DateField(blank=True, null=True)
    message = models.TextField(max_length=300,blank=True, null=True)
    status = models.CharField(max_length=20, default="Pending",blank=True, null=True)
    created_date = models.DateField(auto_now_add=True,blank=True, null=True)


