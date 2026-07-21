from django.contrib import admin
from .models import *

# Registered models are here.

admin.site.register(LoginTable)
admin.site.register(DepartmentTable)
admin.site.register(StudentTable)
admin.site.register(StaffTable)
admin.site.register(CompanyTable)
admin.site.register(ProjectTable)
admin.site.register(ComplaintTable)
admin.site.register(FeedbackTable)
admin.site.register(ShortlistTable)
admin.site.register(ConferenceRequestTable)