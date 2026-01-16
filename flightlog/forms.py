from django import forms
from flightlog.models import Flight, FlightLeg, Profile, EvaluationReport, TaskEvaluation  # Unit, Mission,
from django.contrib.auth import authenticate
from datetime import date


class loginForm(forms.Form):
    dodid = forms.CharField(required=True, max_length=10, label="DODID", widget=forms.TextInput(
        attrs={'id': 'username', 'name': 'username'}))
    password = forms.CharField(required=True, max_length=20, label="Password", widget=forms.TextInput(
        attrs={'id': 'password', 'name': 'password'}))

    def clean(self):
        cleaned_data = super().clean()
        dodid = cleaned_data.get("dodid")
        password = cleaned_data.get("password")

        user = authenticate(username=dodid, password=password)
        if not user:
            raise forms.ValidationError("Invalid username/password")

        return cleaned_data


class profileForm(forms.ModelForm):

    password = forms.CharField(label="Password", max_length=20,
                               widget=forms.PasswordInput(attrs={'id': 'password'}))
    confirm = forms.CharField(label="Confirm", max_length=20, widget=forms.PasswordInput(
        attrs={'id': 'confirm_password'}))

    class Meta:
        model = Profile
        fields = ('dodid', 'dob', 'mos', 'flt_status',
                  'rank', 'unit', 'component')
        exclude = ('user',)
        labels = {
            'dodid': 'DODID',
            'dob': 'Date of Birth',
            'mos': 'Military Occupational Specialty (MOS)',
            'flt_status': 'Flight Status',
            'rank': 'Rank',
            'unit': 'Unit',
            'component': 'Component',
        }
        widgets = {
            'dodid': forms.TextInput(attrs={'id': 'dodid', 'name': 'dodid'}),
            'dob': forms.DateInput(attrs={'id': 'dob', 'name': 'dob', 'type': 'date'}),
            'mos': forms.TextInput(attrs={'id': 'mos', 'name': 'mos'}),
            'flt_status': forms.Select(attrs={'id': 'flt_status', 'name': 'flt_status'}),
            'rank': forms.Select(attrs={'id': 'rank', 'name': 'rank'}),
            'unit': forms.TextInput(attrs={'id': 'unit', 'name': 'unit'}),
            'component': forms.Select(attrs={'id': 'component', 'name': 'component'})
        }

    def clean(self):
        cleaned_data = super().clean()

        password1 = cleaned_data.get('password')
        password2 = cleaned_data.get('confirm')
        if password1 and password2 and password1 != password2:

            raise forms.ValidationError("Passwords did not match.")

        return cleaned_data


class editProfileForm(forms.Form):
    full_name = forms.CharField(required=True, max_length=20, label="Full Name",
                                widget=forms.TextInput(attrs={'id': 'name', 'name': 'name'}))
    dodid = forms.CharField(required=True, max_length=10, label="DODID", widget=forms.TextInput(
        attrs={'id': 'username', 'name': 'username'}))

    RANK_CHOICES = [

        # Enlisted ranks
        ('E1', 'Private (E-1)'),
        ('E2', 'Private (E-2)'),
        ('E3', 'Private First Class (E-3)'),
        ('E4', 'Specialist (E-4)'),
        ('E5', 'Sergeant (E-5)'),
        ('E6', 'Staff Sergeant (E-6)'),
        ('E7', 'Sergeant First Class (E-7)'),
        ('E8', 'Master Sergeant (E-8)'),
        ('E9', 'Sergeant Major (E-9)'),

        # Officer ranks
        ('O1', 'Second Lieutenant (O-1)'),
        ('O2', 'First Lieutenant (O-2)'),
        ('O3', 'Captain (O-3)'),
        ('O4', 'Major (O-4)'),
        ('O5', 'Lieutenant Colonel (O-5)'),
        ('O6', 'Colonel (O-6)'),
        ('O7', 'Brigadier General (O-7)'),
        ('O8', 'Major General (O-8)'),
        ('O9', 'Lieutenant General (O-9)'),
        ('O10', 'General (O-10)'),

        # Warrant Officer ranks
        ('WO1', 'Warrant Officer 1 (WO-1)'),
        ('CW2', 'Chief Warrant Officer 2 (CW2)'),
        ('CW3', 'Chief Warrant Officer 3 (CW3)'),
        ('CW4', 'Chief Warrant Officer 4 (CW4)'),
        ('CW5', 'Chief Warrant Officer 5 (CW5)'),
    ]
    rank = forms.ChoiceField(choices=RANK_CHOICES, label="Rank", widget=forms.Select(
        attrs={'id': 'rank', 'name': 'rank'}))
    unit = forms.CharField(required=True, max_length=30, label="Unit Assignment",
                           widget=forms.TextInput(attrs={'id': 'unit', 'name': 'unit'}))

    # no field specific specifications yet


class ProfileCompletionForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('dodid', 'dob', 'mos', 'flt_status',
                  'rank', 'unit', 'component')
        labels = {
            'dodid': 'DODID',
            'dob': 'Date of Birth',
            'mos': 'Military Occupational Specialty (MOS)',
            'flt_status': 'Flight Status',
            'rank': 'Rank',
            'unit': 'Unit',
            'component': 'Component',
        }
        widgets = {
            'dodid': forms.TextInput(attrs={'id': 'dodid', 'name': 'dodid'}),
            'dob': forms.DateInput(attrs={'id': 'dob', 'name': 'dob', 'type': 'date'}),
            'mos': forms.TextInput(attrs={'id': 'mos', 'name': 'mos'}),
            'flt_status': forms.Select(attrs={'id': 'flt_status', 'name': 'flt_status'}),
            'rank': forms.Select(attrs={'id': 'rank', 'name': 'rank'}),
            'unit': forms.Select(attrs={'id': 'unit', 'name': 'unit'}),
            'component': forms.Select(attrs={'id': 'component', 'name': 'component'})
        }


class flightForm(forms.ModelForm):
    # Flight Model Form
    class Meta:
        model = Flight
        fields = ('flt_date', 'flt_start', 'flt_end', 'flt_hrs', 'mission')
        labels = {'Flight Date', 'Flight Start Time',
                  'Flight Duration (Hours)', 'Mission Type'}
        widgets = {
            'flt_date': forms.DateInput(attrs={'id': 'flt_date', 'name': 'flt_date', 'type': 'date'}),
            'flt_start': forms.TimeInput(attrs={'id': 'flt_start', 'name': 'flt_start', 'type': 'time'}),
            'flt_end': forms.TimeInput(attrs={'id': 'flt_end', 'name': 'flt_end', 'type': 'time'}),
            'flt_hrs': forms.NumberInput(attrs={'id': 'flt_hrs', 'name': 'flt_hrs', 'type': 'number', 'step': '0.01'}),
            # group needs to decide if we want drop down or text entry here
            'mission': forms.TextInput(attrs={'id': 'mission', 'name': 'mission'})
        }

    # flt date cannot be a date in the future
    def clean_flt_date(self):
        flt_date = self.cleaned_data.get('flt_date')
        if flt_date > date.today():
            raise forms.ValidationError(
                "Flight date cannot be set in the future.")
        return flt_date

    # end time cannot be before start time
    def clean_flt_end(self):
        flt_end = self.cleaned_data.get('flt_end')
        flt_start = self.cleaned_data.get('flt_start')
        if flt_start > flt_end:
            raise forms.ValidationError(
                "Flight start time must come before flight end time.")
        return flt_end


class flightLegDetailsForm(forms.ModelForm):
    class Meta:
        model = FlightLeg
        fields = ('leg_num', 'ser_num', 'acft_mds', 'acft_org', 'dep_airfield',
                  'arr_airfield', 'condition', 'condition_hrs', 'duty', 'seat')
        exclude = ('flight', 'crew_member')
        labels = {'Leg Number', 'Aircraft Serial Number', 'Aircraft Model Designation', 'Aircraft Organization/Owner',
                  'Departure Airfield', 'Arrival Airfield', 'Flight Condition', 'Condition Hours', 'Duty Assigned', 'Seat Occupied'}
        widgets = {
            'leg_num': forms.NumberInput(attrs={'id': 'leg_num', 'name': 'leg_num'}),
            'ser_num': forms.TextInput(attrs={'id': 'ser_num', 'name': 'ser_num'}),
            'acft_mds': forms.TextInput(attrs={'id': 'acft_mds', 'name': 'acft_mds'}),
            'acft_org': forms.TextInput(attrs={'id': 'acft_org', 'name': 'acft_org'}),
            'dep_airfield': forms.TextInput(attrs={'id': 'dep_airfield', 'name': 'dep_airfield'}),
            'arr_airfield': forms.TextInput(attrs={'id': 'arr_airfield', 'name': 'arr_airfield'}),
            'condition': forms.TextInput(attrs={'id': 'condition', 'name': 'condition'}),
            'condition_hrs': forms.NumberInput(attrs={'id': 'condition_hrs', 'name': 'condition_hrs', 'step': '0.01'}),
            'duty': forms.TextInput(attrs={'id': 'duty', 'name': 'duty'}),
            'seat': forms.TextInput(attrs={'id': 'seat', 'name': 'seat'})
        }

    # no field specific specifications yet


class evaluationReport(forms.ModelForm):
    class Meta:
        model = EvaluationReport
        fields = ('evaluator', 'evaluated_user', 'flight')
        labels = {'evaluator': 'Evaluator',
                  'evaluated_user': 'Evaluated User', 'flight': 'Flight'}
        widgets = {
            'evaluator': forms.TextInput(attrs={'id': 'evaluator', 'name': 'evaluator', 'placeholder': "Enter evaluator DODID"}),
            'evaluated_user': forms.TextInput(attrs={'id': 'evaluated_user', 'name': 'evaluated_user', 'placeholder': "Enter evaluated SM DODID"}),
            'flight': forms.TextInput(attrs={'id': 'flight', 'name': 'flight', 'placholder': "Enter flight ID"}),
        }

        # evaluator and evaluated user cannot be the same
        def clean(self):
            cleaned_data = super().clean()
            evaluator = cleaned_data.get('evaluator')
            evaluated = cleaned_data.get('evaluated_user')

            if evaluator == evaluated:
                raise forms.ValidationError(
                    "Evaluator and evaluated user cannot be the same person.")

            return cleaned_data


class taskEvaluationForm(forms.ModelForm):
    class Meta:
        model = TaskEvaluation
        fields = ('requirement', 'score', 'comments')
        exclude = ('evaluation',)
        labels = {'requirement': 'Requirement',
                  'score': 'Score', 'comments': 'Comments'}
        widgets = {
            'requirement': forms.TextInput(attrs={'id': 'requirement', 'name': 'requirement', 'placeholder': "Enter Requirement"}),
            # group decision required: how will we score?
            'score': forms.Select(attrs={'id': 'score', 'name': 'score[]'}),
            'comments': forms.TextInput(attrs={'id': 'comments', 'name': 'comments[]', 'placeholder': "Enter Comments"})
        }
