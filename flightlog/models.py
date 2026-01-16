from django.db import models

# Create your models here.
from django.contrib.auth.models import User
from django.db import models


class Unit(models.Model):
    # Unit Code (e.g., "WAYCB0")
    unit_code = models.CharField(max_length=6, primary_key=True)

    # Unit Name (e.g., "2-25 AHB, B Co")
    unit_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.unit_code} - {self.unit_name}"


class Profile(models.Model):
    # Link to the user model
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="profile")

    # Department of Defense Identification Number (DODID)
    dodid = models.CharField(max_length=20, primary_key=True)

    # Date of Birth
    dob = models.DateField(null=True, blank=True)

    # Military Occupational Specialty (MOS)
    mos = models.CharField(max_length=10, blank=True, null=True)

    # Flight Status (R, NR, UAS)
    FLT_STATUS_CHOICES = [
        ('R', 'Rated'),
        ('NR', 'Non-Rated'),
        ('UAS', 'UAS'),
    ]
    flt_status = models.CharField(
        max_length=10, choices=FLT_STATUS_CHOICES, blank=True, null=True)

    # Rank (Army ranks, up to E-9, O-10)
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
    rank = models.CharField(
        max_length=5, choices=RANK_CHOICES, blank=True, null=True)

    # Unit (Company UIC)
    unit = models.ForeignKey(
        Unit, on_delete=models.SET_NULL, null=True, blank=True)

    # Component (RA, NG, R)
    COMPONENT_CHOICES = [
        ('RA', 'Regular Army'),
        ('NG', 'National Guard'),
        ('R', 'Reserves'),
    ]
    component = models.CharField(
        max_length=3, choices=COMPONENT_CHOICES, blank=True, null=True)

    # Role choices
    ROLE_CHOICES = [
        ('admin', 'Administrator'),
        ('evaluator', 'Evaluator'),
        ('user', 'Regular User'),
    ]

    # Role field with default as regular user
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='user',
        blank=False,
        null=False
    )

    def __str__(self):
        return f"Profile of {self.user.username}"


class Mission(models.Model):

    # Name of the mission (fixing the __str__ reference)
    mission_name = models.CharField(max_length=255)

    # Type of mission, training, combat, etc.
    mission_type = models.CharField(max_length=2)

    # ATM Tasks Trained
    tasks_trained = models.TextField()

    def __str__(self):
        return self.mission_name


class Flight(models.Model):

    # Unique flight identifier
    flt_id = models.CharField(max_length=20, unique=True, default="")

    # Date of the flight
    flt_date = models.DateField()

    # Flight start and end time
    flt_start = models.TimeField()
    flt_end = models.TimeField()

    mission = models.ForeignKey(
        Mission, on_delete=models.CASCADE, related_name='flights')  # Link to mission

    # Flight duration in hours (decimal, e.g., 1.5 for 1 hour and 30 minutes)
    flt_hrs = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"Flight {self.id} on {self.flt_date} from {self.flt_start} to {self.flt_end}"


class FlightLeg(models.Model):
    # Foreign Key to the Flight model (one flight can have multiple legs)
    flight = models.ForeignKey(
        Flight, on_delete=models.CASCADE, related_name="legs")

    # Leg number (e.g., 1, 2, 3, etc.)
    leg_num = models.PositiveIntegerField()

    # Acft serial number
    ser_num = models.CharField(max_length=10, unique=True)

    # Aircraft Model Designation Series (e.g., "UH-60")
    acft_mds = models.CharField(max_length=10)

    # Aircraft organization/owner (UIC)
    acft_org = models.ForeignKey(
        Unit, on_delete=models.SET_NULL, null=True, blank=True, related_name="aircraft")

    # Departure airfield
    dep_airfield = models.CharField(max_length=10)

    # Arrival airfield
    arr_airfield = models.CharField(max_length=10)

    # Foreign Key to the Profile model (linking dodid to the user’s profile)
    crew_member = models.ForeignKey(
        Profile, on_delete=models.SET_NULL, null=True, blank=True)

    # Flight condition (e.g., D, N, NG)
    condition = models.CharField(max_length=2, blank=True, null=True)

    # Condition hours spent during this leg (e.g., number of hours under a specific condition)
    condition_hrs = models.DecimalField(
        max_digits=5, decimal_places=2, default=0)

    # Duty assigned for this leg (e.g., PC, PI)
    duty = models.CharField(max_length=50)

    # Seat occupied by the crew member (e.g., L, R, F, B)
    seat = models.CharField(max_length=50)

    class Meta:
        # This ensures that the combination of flight and leg_num is unique
        unique_together = ['flight', 'leg_num']
        # Legs to be ordered by leg_num
        ordering = ['flight', 'leg_num']

    def __str__(self):
        return f"Leg {self.leg_num} of Flight {self.flight.id} ({self.dep_airfield} to {self.arr_airfield})"


class EvaluationReport(models.Model):
    # Evaluator writing the report
    evaluator = models.ForeignKey(
        Profile, on_delete=models.CASCADE, related_name="evaluations_made")
    # User being evaluated
    evaluated_user = models.ForeignKey(
        Profile, on_delete=models.CASCADE, related_name="evaluations_received")
    # Flight being evaluated
    flight = models.ForeignKey(
        Flight, on_delete=models.CASCADE, related_name="evaluations")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Evaluation for {self.evaluated_user.user.username} by {self.evaluator.user.username} on Flight {self.flight.id}"


class TaskEvaluation(models.Model):
    evaluation = models.ForeignKey(
        EvaluationReport, on_delete=models.CASCADE, related_name="tasks")  # Link to Evaluation Report
    # Task requirement being evaluated
    requirement = models.CharField(max_length=50)

    SCORE_CHOICES = [
        ('A', 'A'),
        ('C', 'B'),
        ('C', 'C'),
    ]
    score = models.CharField(
        max_length=1, choices=SCORE_CHOICES,)  # Score for the task
    comments = models.TextField(blank=True, null=True)  # Additional comments

    class Meta:
        # Prevent duplicate requirement evaluations in the same report
        unique_together = ['evaluation', 'requirement']

    def __str__(self):
        return f"{self.requirement} - {self.score} (Evaluation {self.evaluation.id})"
