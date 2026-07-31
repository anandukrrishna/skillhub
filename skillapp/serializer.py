from rest_framework.serializers import ModelSerializer
from .models import *
from rest_framework import serializers
class LoginSerializer(ModelSerializer):
    class Meta:
        model=LoginTable
        fields=['username','password']

class DepartmentSerializer(ModelSerializer):
    class Meta:
        model=DepartmentTable
        fields=['name']

class StaffSerializer(ModelSerializer):
    class Meta:
        model = StaffTable
        fields = ['name','departmentid','qualification','email','phone','address','photo']

class StudentSerializer(ModelSerializer):
    class Meta:
        model = StudentTable
        fields = ['name','departmentid','dob','gender','email','phone','address','photo']

class CompanySerializer(ModelSerializer):
    class Meta:
        model = CompanyTable
        fields = ['name','website','location','email','phone','description','logo']

class ProjectSerializer(ModelSerializer):
    class Meta:
        model=ProjectTable
        fields=['name','description','file']

class ComplaintSerializer(ModelSerializer):
    class Meta:
        model = ComplaintTable
        fields = ['complaint','reply']

class FeedbackSerializer(ModelSerializer):
    project_name = serializers.CharField(source='projectid.name', read_only=True)
    student_name = serializers.CharField(source='projectid.studentid.name', read_only=True)
    class Meta:
        model = FeedbackTable
        fields = ['feedback','rating','projectid', 'project_name', 'student_name']

class ConferenceRequestSerializer(ModelSerializer):
    class Meta:
        model = ConferenceRequestTable
        fields = ['conferencename','venue','conference_date','message']
  