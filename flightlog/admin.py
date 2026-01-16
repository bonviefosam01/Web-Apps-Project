from django.contrib import admin
from django.contrib import admin
from flightlog.models import Unit, Profile, Mission, Flight, FlightLeg, EvaluationReport, TaskEvaluation

admin.site.register(Unit)
admin.site.register(Profile)
admin.site.register(Mission)
admin.site.register(Flight)
admin.site.register(FlightLeg)
admin.site.register(EvaluationReport)
admin.site.register(TaskEvaluation)

# Register your models here.
