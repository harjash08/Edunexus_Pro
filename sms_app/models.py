# from xxlimited import new
from django.db import models
import uuid
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.utils.text import slugify
from django.core.validators import MinValueValidator
from django.conf import settings
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta

class OTP(models.Model):
    email = models.EmailField(null=True, blank=True)
    mobile = models.CharField(max_length=15, null=True, blank=True)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "otp"





# class School(models.Model):

#     login_id = models.ForeignKey(
#         settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="schools"
#     )

#     name = models.CharField(max_length=255, null=True, blank=True)
#     code = models.CharField(max_length=50, null=True, blank=True)
#     slug = models.SlugField(max_length=255, null=True, blank=True, unique=True)

#     email = models.EmailField(null=True, blank=True)
#     phone = models.CharField(max_length=15, null=True, blank=True)

#     address = models.TextField(null=True, blank=True)
#     city = models.CharField(max_length=100, null=True, blank=True)
#     state = models.CharField(max_length=100, null=True, blank=True)
#     country = models.CharField(max_length=100, null=True, blank=True)
#     pincode = models.CharField(max_length=10, null=True, blank=True)

#     is_active = models.BooleanField(null=True, blank=True)
#     created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
#     updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)

#     def __str__(self):
#         return self.name

#     class Meta:
#         db_table = "school"

#     def save(self, *args, **kwargs):
#         print("Name:", self.name)
#         print("Slug before:", self.slug)

#         if not self.slug and self.name:
#             self.slug = generate_unique_slug(School, self.name)

#         print("Slug after:", self.slug)

#         super().save(*args, **kwargs)

#     def __str__(self):
#         return self.name


# # -----------SCHOLL FEATURE---------
# class Feature(models.Model):
#     name = models.CharField(max_length=100, unique=True)

#     def __str__(self):
#         return self.name

#     class Meta:
#         db_table = "feature"


# # --------ADD SCHOOL FEATURE---------
# class SchoolFeature(models.Model):
#     school = models.ForeignKey("School", on_delete=models.CASCADE)
#     feature = models.ForeignKey(Feature, on_delete=models.CASCADE)
#     is_enabled = models.BooleanField(default=True)

#     class Meta:
#         unique_together = ("school", "feature")
#         db_table = "school_feature"
        
#     def __str__(self):
#         return self.feature.name
    


# # ------------MODUL LIST------------


# class Module(models.Model):
#     name = models.CharField(max_length=100)
#     code = models.CharField(max_length=50, unique=True)  # e.g. STUDENT, FEES
#     description = models.TextField(blank=True, null=True)
#     for_role = models.ForeignKey(
#         Feature, on_delete=models.CASCADE, null=True, blank=True
#     )
#     is_active = models.BooleanField(default=True)

#     class Meta:
#         db_table = "module"
#         ordering = ["name"]

#     def __str__(self):
#         return f"{self.name} ({self.code})"

# # -------------USER ACCESS MODUL--------


# class UserModuleAccess(models.Model):
#     user = models.ForeignKey(
#         settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="module_access"
#     )

#     module = models.ForeignKey(
#         Module, on_delete=models.CASCADE, related_name="user_access"
#     )

#     class Meta:
#         db_table = "user_module_access"
#         unique_together = ("user", "module")
#         indexes = [
#             models.Index(fields=["user"]),
#             models.Index(fields=["module"]),
#         ]

#     def __str__(self):
#         return f"{self.user} -> {self.module.code}"

from django.db import models



    
class CustomUser(AbstractUser):
    

    GENDER = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ]

    user_id = models.AutoField(primary_key=True)
    email = models.EmailField(max_length=50, unique=True)
    gender=models.CharField(max_length=10,choices=GENDER,blank=True,null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []

    class Meta:
        db_table = 'users'
        indexes = [
            models.Index(fields=['email'], name='idx_email'),
            models.Index(fields=['created_at'], name='idx_created_at'),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.role})"

class Subject(models.Model):
    subject_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)



    def __str__(self):
        return f"{self.name}"

    class Meta:
        db_table = "subject"

class Faculty(models.Model):
    faculty_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True
    )
    name = models.CharField(max_length=100, null=True, blank=True)

    address = models.TextField(null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.category})"

    class Meta:
        db_table = "faculty"

class AcademicYear(models.Model):
    academic_year_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=20)  # 2025-26
    start_month = models.PositiveSmallIntegerField(null=True, blank=True)
    end_month = models.PositiveSmallIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=False)

    def get_start_year(self):
        if self.name and len(self.name) >= 4 and self.name[:4].isdigit():
            return int(self.name[:4])
        return None

    def get_month_numbers(self):
        if not self.start_month or not self.end_month:
            return []

        if self.start_month <= self.end_month:
            return list(range(self.start_month, self.end_month + 1))

        return list(range(self.start_month, 13)) + list(range(1, self.end_month + 1))

    def get_billing_periods(self):
        start_year = self.get_start_year()
        months = self.get_month_numbers()

        if not start_year:
            return []

        periods = []
        for month in months:
            year = start_year
            if (
                self.start_month
                and self.start_month > self.end_month
                and month < self.start_month
            ):
                year = start_year + 1
            periods.append(f"{year}-{month:02d}")

        return periods

    def __str__(self):
        return self.name

    class Meta:
        db_table = "academic_year"


class Shift(models.Model):
    shift_id = models.AutoField(primary_key=True)
    shift_name = models.CharField(max_length=100, null=True, blank=True)
    start_time=models.TimeField(null=True, blank=True)
    end_time=models.TimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.shift_name}"

    class Meta:
        db_table = "shift"

class Course(models.Model):
    course_id = models.AutoField(primary_key=True)
    course_name = models.CharField(max_length=100, null=True, blank=True)
    stream = models.CharField(max_length=100, null=True, blank=True)
    medium= models.CharField(max_length=100, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.course_name}"

    class Meta:
        db_table = "course"

class SchoolClass(models.Model):


    CLASS_CHOICES = [

        ("class8", "Class 8"),
        ("class9_basic", "Class 9 Basic Math"),
        ("class9_standard", "Class 9 Standard Math"),
        ("class9_advanced", "Class 9 Advanced Math"),
        ("class10_basic", "Class 10 Basic Math"),
        ("class10_standard", "Class 10 Standard Math"),
        ("class10_advanced", "Class 10 Advanced Math"),
        # Streams after 10
        ("class11_science", "Class 11 Science"),
        ("class11_arts", "Class 11 Arts"),
        ("class11_commerce", "Class 11 Commerce"),
        ("class12_science", "Class 12 Science"),
        ("class12_arts", "Class 12 Arts"),
        ("class12_commerce", "Class 12 Commerce"),
    ]
    MEDIUM=[
        ("english","ENGLISH"),
        ("gujarati","GUJARATI")
    ]
    class_id = models.AutoField(primary_key=True)
    school_class = models.CharField(max_length=70, choices=CLASS_CHOICES)
    medium=models.CharField(max_length=70, choices= MEDIUM)
    academic_year = models.ForeignKey(AcademicYear,on_delete=models.CASCADE, null=True, blank=True)
    shift = models.ForeignKey(Shift,on_delete=models.CASCADE, null=True, blank=True)
    course = models.ForeignKey(Course,on_delete=models.CASCADE, null=True, blank=True)


    def __str__(self):
        return self.school_class

    class Meta:
        db_table = "school_class"

class ClassSubject(models.Model):
    classes=models.ForeignKey(SchoolClass,on_delete=models.CASCADE, null=True, blank=True)
    subject=models.ForeignKey(Subject,on_delete=models.CASCADE, null=True, blank=True)
    faculty=models.ForeignKey(Faculty,on_delete=models.CASCADE, null=True, blank=True)
    

    class Meta:
        db_table = "class_subject"
class Student(models.Model):

    student_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True
    )
    gr_no= models.PositiveIntegerField(unique=True)

    admission = models.OneToOneField(  # VERY IMPORTANT
        "Admission", on_delete=models.SET_NULL, null=True, blank=True
    )
    school_class = models.ForeignKey(
        SchoolClass, on_delete=models.CASCADE, null=True, blank=True
    )
    name = models.CharField(max_length=100, blank=True, null=True)
    father_name = models.CharField(max_length=100, blank=True, null=True)
    mother_name = models.CharField(max_length=100, blank=True, null=True)

    date_of_birth = models.DateField(blank=True, null=True)
    mobile = models.CharField(max_length=12, blank=True, null=True)

    
    def __str__(self):
        return f"{self.gr_no}"

    class Meta:
        db_table = "student"
        constraints = [
            models.UniqueConstraint(
                fields=["gr_no"],
                name="unique_school_gr_no",
            )
        ]

class Parent(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    perents_of = models.ForeignKey(Student, on_delete=models.CASCADE)

    class Meta:
        db_table = "parents"

class StudentParent(models.Model):

    RELATIONSHIP_CHOICES = [
        ("FATHER", "Father"),
        ("MOTHER", "Mother"),
        ("GUARDIAN", "Guardian"),
    ]
    student_parent_id=models.AutoField(primary_key=True)

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="parent_mappings",
    )

    parent = models.ForeignKey(
        Parent,
        on_delete=models.CASCADE,
        related_name="student_mappings",
    )

    relationship = models.CharField(
        max_length=20,
        choices=RELATIONSHIP_CHOICES,
    )

    is_primary = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "student_parent"
        unique_together = ("student", "parent")






class AdmissionForm(models.Model): #created by admin 

    academic_year = models.ForeignKey(
        AcademicYear, on_delete=models.SET_NULL, null=True, blank=True
    )

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)

    is_active = models.BooleanField(default=False)
    fees_enable = models.BooleanField(default=False)

    FEE_TYPE_CHOICES = (
        ("general", "General"),
        ("individual", "Individual"),
    )

    fee_type = models.CharField(
        max_length=20, choices=FEE_TYPE_CHOICES, null=True, blank=True
    )
    fees = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    unique_link = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title}"

    class Meta:
        db_table = "admission_form"


# ======newww addd======
class Admission(models.Model): 

    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    )


    form = models.ForeignKey(
        AdmissionForm, on_delete=models.SET_NULL, null=True, blank=True
    )

    temp_user = models.ForeignKey(  # IMPORTANT
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="admissions",
    )
    admission_number = models.CharField(
        max_length=50, unique=True, null=True, blank=True
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    submitted_at = models.DateTimeField(auto_now_add=True)

    fee_amount = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    pay_process = models.BooleanField(default=False)

    fee_verified = models.BooleanField(default=False)

    fee_verified_at = models.DateTimeField(null=True, blank=True)

    fee_verified_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="verified_fees",
    )

    class Meta:
        db_table = "admission"

class AdmissionDetails(models.Model): #form filled by parent for admission

    admission = models.OneToOneField(
        Admission,
        on_delete=models.CASCADE,
        related_name="details"
    )

    # Student Details
    student_name = models.CharField(max_length=255)
    date_of_birth = models.DateField()
    
    GENDER_CHOICES = (
        ("male", "Male"),
        ("female", "Female"),
        ("other", "Other"),
    )
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    class_applied = models.ForeignKey(
        SchoolClass,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    # Parent / Guardian Details
    guardian_name = models.CharField(max_length=255, blank=True)
    guardian_email = models.EmailField()
    guardian_phone = models.CharField(max_length=15)

    # Address Details
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "admission_details"

    def __str__(self):
        return self.student_name

    
class AdmissionFeeStructure(models.Model): #define admission fees per class


    admission_form = models.ForeignKey(
        AdmissionForm, on_delete=models.CASCADE, related_name="fee_structures"
    )
    class_name = models.ForeignKey(
        SchoolClass, on_delete=models.CASCADE, null=True, blank=True
    )
    fee_amount = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )

    def __str__(self):
        return f"{self.class_name} - {self.fee_amount}"

    class Meta:
        db_table = "admission_fee_structure"


class DocumentField(models.Model):   #created by admin which tell which documents are need to be submitted


    form = models.ForeignKey(
        AdmissionForm, on_delete=models.CASCADE, related_name="document_fields"
    )

    label = models.CharField(max_length=255)

    is_required = models.BooleanField(default=False)

    order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "document_field"


# # ======newww addd======
class AdmissionDocument(models.Model):   #used by parent to upload  documents 


    admission = models.ForeignKey(
        Admission, on_delete=models.CASCADE, related_name="documents"
    )

    document_field = models.ForeignKey(DocumentField, on_delete=models.CASCADE)

    file = models.FileField(upload_to="admission_documents/")

    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "admission_document"


class AdmissionFee(models.Model): #store admission fees


    admission_number = models.CharField(max_length=100, null=True, blank=True)

    amount = models.IntegerField()
    currency = models.CharField(max_length=10, default="INR")

    razorpay_order_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_payment_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_signature = models.CharField(max_length=255, blank=True, null=True)

    payment_mode = models.CharField(
        max_length=100, null=True, blank=True
    )  # fill while Admission prossecc by student

    fee_verify = models.BooleanField(default=False)  # fee managment verify tanf change

    created_at = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = "admission_fee"





class TempUser(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    # username = models.CharField(max_length=150, unique=True)
    # mobile_number = models.CharField(max_length=15, unique=True)
    email = models.EmailField(blank=True, null=True)
    

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "temp_user"





class RazorPayData(models.Model):
    razorpay_key_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_secret_key = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        db_table = "razor_pay_data"






# class AssignClass(models.Model):


#     teacher = models.ForeignKey(Staff, on_delete=models.CASCADE, null=True, blank=True)
#     subject = models.ForeignKey(
#         Subject, on_delete=models.CASCADE, null=True, blank=True
#     )
#     division = models.ForeignKey(
#         Division, on_delete=models.CASCADE, null=True, blank=True
#     )
#     is_class_teacher = models.BooleanField(default=False)


#     def __str__(self):
#         return f"{self.teacher} - {self.subject} - {self.division}"

#     class Meta:
#         db_table = "assign_class"


# ========= TIME TABLE MODEL============


class Tt_year(models.Model):
    
    year = models.CharField(max_length=10, null=True, blank=True)

    class Meta:
        db_table = "tt_year"


class Tt_day(models.Model):
    DAY_CHOICES = [
        ("monday", "Monday"),
        ("tuesday", "Tuesday"),
        ("wednesday", "Wednesday"),
        ("thursday", "Thursday"),
        ("friday", "Friday"),
        ("saturday", "Saturday"),
    ]

    
    year = models.ForeignKey(Tt_year, on_delete=models.CASCADE, null=True, blank=True)
    day = models.CharField(max_length=50, choices=DAY_CHOICES, null=True, blank=True)
    class_subject = models.ForeignKey(
        ClassSubject, on_delete=models.CASCADE, null=True, blank=True
    )
    lecture = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = "tt_day"


class Tt_day_time(models.Model):
    
    day = models.ForeignKey(Tt_day, on_delete=models.CASCADE, null=True, blank=True)
    start = models.TimeField(null=True, blank=True)
    end = models.TimeField(null=True, blank=True)

    class Meta:
        db_table = "tt_day_time"


class Tt_breaks(models.Model):
    day = models.ForeignKey(Tt_day, on_delete=models.CASCADE, null=True, blank=True)
    total_breaks = models.IntegerField(null=True, blank=True)
    breaks = models.IntegerField(null=True, blank=True)
    time = models.CharField(max_length=50, null=True, blank=True)
    description = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        db_table = "tt_breaks"


class Lecture(models.Model):

    lecture_number = models.PositiveIntegerField()
    name = models.CharField(max_length=50)

    class Meta:
        db_table = "lecture"
        unique_together = ("lecture_number",)

    def __str__(self):
        return self.name


class Time_table(models.Model):

    year = models.ForeignKey(Tt_year, on_delete=models.CASCADE)

    class_subject = models.ForeignKey(
        ClassSubject,
        on_delete=models.CASCADE
    )

    teacher = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE
    )

    lecture = models.ForeignKey(
        Lecture,
        on_delete=models.CASCADE
    )

    day = models.CharField(max_length=20)

    start = models.TimeField()
    end = models.TimeField()

    class Meta:
        db_table = "time_table"


class AttendanceTimeRule(models.Model):


    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
    half_day_time = models.TimeField(null=True, blank=True)

    class Meta:
        db_table = "attendance_time_rule"


class AttendanceLocation(models.Model):


    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    radius = models.DecimalField(max_digits=10, decimal_places=2)
    time_rule = models.ForeignKey(AttendanceTimeRule, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return f"Attendance Location for Edunexux-pro"

    class Meta:
        db_table = "attendance_location"


class Attendance(models.Model): 
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=255, null=True, blank=True)
    category = models.CharField(max_length=20, null=True, blank=True)
    attendance_date = models.DateField(default=timezone.localdate, db_index=True)
    date_time = models.DateTimeField(null=True, blank=True)
    is_present = models.BooleanField(default=False)
    is_half_day = models.BooleanField(default=False)
    check_in = models.DateTimeField(null=True, blank=True)
    check_out = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "attendance"
        constraints = [
            models.UniqueConstraint(
                fields=["faculty", "attendance_date"],
                name="unique_staff_attendance_per_day",
            )
        ]

        indexes = [
            models.Index(
                fields=["attendance_date"],
                name="attendance_school_date_idx",
            )
        ]

    def __str__(self):
        return f"{self.name} - {self.attendance_date}"
    
class StudentAttendance(models.Model):



    student = models.ForeignKey(
        "Student",
        on_delete=models.CASCADE,
        related_name="attendance_records",
    )
    lecture=models.ForeignKey(
        "Lecture",
        on_delete=models.CASCADE,
        related_name="lecture_present",
    )

    attendance_by = models.ForeignKey(
        "Faculty",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="taken_attendance",
    )

    is_present = models.BooleanField(default=False)

    attendance_date = models.DateField(auto_now_add=True)

    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        db_table = "student_attendance"
        unique_together = ("student", "attendance_date")

    def __str__(self):
        return f"{self.student} - {self.attendance_date}"
class Request(models.Model):

    REQUEST_TYPES = [
        ("bonafide", "Bonafide Certificate"),
        ("leave", "Leave Request"),
        ("fee_concession", "Fee Concession"),
        ("correction", "Information Correction"),
        ("other", "Other"),
    ]

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    ]

    requested_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="requests"
    )

    request_type = models.CharField(
        max_length=50,
        choices=REQUEST_TYPES
    )

    subject = models.CharField(max_length=255)
    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    admin_remarks = models.TextField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)



class Announcement(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()

    publish_at = models.DateTimeField()  # when it becomes visible
    expires_at = models.DateTimeField(null=True, blank=True)  # optional

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "announcement"


class AnnouncementTarget(models.Model):

    TARGET_TYPE = [
        ("ALL", "All"),
        ("ROLE", "Role"),
        ("CLASS", "Class"),
        ("SPECIFIC", "Specific User"),
    ]

    announcement = models.ForeignKey(
        Announcement, on_delete=models.CASCADE, related_name="targets"
    )

    target_type = models.CharField(max_length=10, choices=TARGET_TYPE)
    target_id = models.IntegerField(null=True, blank=True)

    class Meta:
        db_table = "announcement_target"


# =============FEE MANAGEMENT TABLE=================


class FeeType(models.Model): # store fee type means tution fees,admission fees,exam fees
    BILLING_CHOICES = [
        ("single", "Single"),
        ("monthly", "Monthly"),
        ("quarterly", "Quarterly"),
        ("half_yearly", "Half-Yearly"),
        ("yearly", "Yearly"),
    ]
    name = models.CharField(
        max_length=100, null=True, blank=True
    )  # Tuition, Transport, Exam
    billing_cycle = models.CharField(
        max_length=20, choices=BILLING_CHOICES, null=True, blank=True
    )

    def __str__(self):
        return self.name or "Fee Type"

    class Meta:
        db_table = "fee_type"


class FeeWiseClass(models.Model): #include class wise fee structure like class 10-20000
    LATE_FEE_TYPE_CHOICES = [
        ("fixed", "Fixed"),
        ("per_day", "Per Day"),
    ]

    feetype = models.ForeignKey(
        FeeType, on_delete=models.CASCADE, null=True, blank=True
    )
    school_class = models.ForeignKey(
        SchoolClass, on_delete=models.CASCADE, null=True, blank=True
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    late_fee_enabled = models.BooleanField(default=False)
    grace_days = models.PositiveIntegerField(default=0)
    late_fee_type = models.CharField(
        max_length=20, choices=LATE_FEE_TYPE_CHOICES, null=True, blank=True
    )
    late_fee_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    max_late_fee = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )

    def __str__(self):
        return f"{self.feetype} - {self.school_class} - {self.amount}"

    class Meta:
        db_table = "fee_wise_class"


class StudentFee(models.Model):  # amount paid by student,how much amount is pending
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("partial", "Partial"),
        ("paid", "Paid"),
        ("cancelled", "Cancelled"),
    ]
    LATE_FEE_TYPE_CHOICES = [
        ("fixed", "Fixed"),
        ("per_day", "Per Day"),
    ]


    academic_year = models.ForeignKey(
        AcademicYear, on_delete=models.CASCADE, null=True, blank=True
    )
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="student_fees"
    )
    feetype = models.ForeignKey(FeeType, on_delete=models.CASCADE)
    fee_wise_class = models.ForeignKey(
        FeeWiseClass, on_delete=models.SET_NULL, null=True, blank=True
    )

    billing_period = models.CharField(
        max_length=20,
        blank=True,
        default="",
        help_text="Example: 2026-04 for monthly, Q1 for quarterly, or blank for single fees.",
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    discount_reference = models.CharField(max_length=255, null=True, blank=True)
    discount_note = models.TextField(null=True, blank=True)
    late_fee_enabled = models.BooleanField(default=False)
    grace_days = models.PositiveIntegerField(default=0)
    late_fee_type = models.CharField(
        max_length=20, choices=LATE_FEE_TYPE_CHOICES, null=True, blank=True
    )
    late_fee_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    max_late_fee = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    fine_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    payment_mode = models.CharField(max_length=100, null=True, blank=True)
    transaction_id = models.CharField(max_length=255, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "student_fee"
        unique_together = ("student", "feetype", "academic_year", "billing_period")

    @property
    def payable_amount(self):
        base_amount = self.amount or 0
        return base_amount + self.fine_amount - self.discount_amount

    @property
    def balance_amount(self):
        return self.payable_amount - self.paid_amount

    def calculate_late_fee(self, today=None):
        from datetime import timedelta
        from django.utils import timezone

        if (
            not self.late_fee_enabled
            or not self.due_date
            or self.status in ["paid", "cancelled"]
        ):
            return 0

        today = today or timezone.localdate()
        penalty_start_date = self.due_date + timedelta(days=self.grace_days)

        if today <= penalty_start_date:
            return 0

        if self.late_fee_type == "fixed":
            late_fee = self.late_fee_amount
        elif self.late_fee_type == "per_day":
            late_days = (today - penalty_start_date).days
            late_fee = self.late_fee_amount * late_days
        else:
            late_fee = 0

        if self.max_late_fee is not None:
            late_fee = min(late_fee, self.max_late_fee)

        return late_fee

    def apply_late_fee(self, today=None, save=True):
        self.fine_amount = self.calculate_late_fee(today=today)
        if save:
            self.save(update_fields=["fine_amount"])
        return self.fine_amount

    def refresh_payment_status(self):
        from django.db.models import Sum
        from django.utils import timezone

        total_paid = (
            self.payments.filter(is_verified=True).aggregate(total=Sum("amount"))[
                "total"
            ]
            or 0
        )
        self.paid_amount = total_paid

        if total_paid <= 0:
            self.status = "pending"
            self.paid_at = None
        elif total_paid >= self.payable_amount:
            self.status = "paid"
            self.paid_at = timezone.now()
        else:
            self.status = "partial"
            self.paid_at = None

        latest_payment = (
            self.payments.filter(is_verified=True)
            .order_by("-payment_date", "-created_at")
            .first()
        )
        if latest_payment:
            self.payment_mode = latest_payment.payment_mode
            self.transaction_id = latest_payment.transaction_id
        else:
            self.payment_mode = None
            self.transaction_id = None

        self.save(
            update_fields=[
                "paid_amount",
                "status",
                "paid_at",
                "payment_mode",
                "transaction_id",
            ]
        )

    def save(self, *args, **kwargs):
        if self.fee_wise_class:
            self.feetype = self.fee_wise_class.feetype
            if self.amount is None:
                self.amount = self.fee_wise_class.amount
            if not self.pk:
                self.late_fee_enabled = self.fee_wise_class.late_fee_enabled
                self.grace_days = self.fee_wise_class.grace_days
                self.late_fee_type = self.fee_wise_class.late_fee_type
                self.late_fee_amount = self.fee_wise_class.late_fee_amount
                self.max_late_fee = self.fee_wise_class.max_late_fee
           



        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student} - {self.feetype} - {self.billing_period or 'single'}"


class StudentFeePayment(models.Model): #store records of fee payment
    PAYMENT_MODE_CHOICES = [
        ("cash", "Cash"),
        ("online", "Online"),
        ("cheque", "Cheque"),
        ("bank_transfer", "Bank Transfer"),
        ("upi", "UPI"),
    ]

    student_fee = models.ForeignKey(
        StudentFee, on_delete=models.CASCADE, related_name="payments"
    )
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="fee_payments"
    )
    feetype = models.ForeignKey(FeeType, on_delete=models.CASCADE)

    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_mode = models.CharField(max_length=20, choices=PAYMENT_MODE_CHOICES)
    transaction_id = models.CharField(max_length=255, null=True, blank=True)
    razorpay_order_id = models.CharField(max_length=255, null=True, blank=True)
    razorpay_payment_id = models.CharField(max_length=255, null=True, blank=True)
    razorpay_signature = models.CharField(max_length=255, null=True, blank=True)
    receipt_number = models.CharField(max_length=100, null=True, blank=True)
    payment_date = models.DateTimeField(null=True, blank=True)
    note = models.TextField(null=True, blank=True)

    collected_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="collected_fee_payments",
    )
    is_verified = models.BooleanField(default=False)
    verified_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="verified_student_fee_payments",
    )
    verified_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "student_fee_payment"

    def save(self, *args, **kwargs):
        if self.student_fee:
            self.student = self.student_fee.student
            self.feetype = self.student_fee.feetype

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student} - {self.feetype} - {self.amount}"


# ---------TABLES FOR SALARY--------


class SalaryComponent(models.Model):
    COMPONENT_TYPE = (
        ("earning", "Earning"),
        ("deduction", "Deduction"),
    )

    name = models.CharField(max_length=255)  # DA, HRA, PF
    component_type = models.CharField(max_length=20, choices=COMPONENT_TYPE) # Deduction,Earning
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "salary_component"



class StaffSalaryComponent(models.Model):

    CALCULATION_TYPE = (
        ("fixed", "Fixed"),
        ("percentage", "Percentage"),
    )

    faculty = models.ForeignKey(
        Faculty, on_delete=models.CASCADE, related_name="salary_components"
    )
    component = models.ForeignKey(SalaryComponent, on_delete=models.CASCADE)

    calculation_type = models.CharField(max_length=20, choices=CALCULATION_TYPE)
    value = models.DecimalField(max_digits=20, decimal_places=2)

    # optional
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "staff_salary_component"


class StaffSalaryPayment(models.Model):
    PAYMENT_MODE = (
        ("online", "Online"),
        ("offline", "Offline"),
    )

    PAYMENT_STATUS = (
        ("pending", "Pending"),
        ("paid", "Paid"),
        ("cancelled", "Cancelled"),
    )

    faculty = models.ForeignKey(
        Faculty, on_delete=models.CASCADE, related_name="salary_payments"
    )

    staff_name = models.CharField(max_length=255, null=True, blank=True)
    staff_category = models.CharField(max_length=100, null=True, blank=True)
    salary_month = models.CharField(
        max_length=7,
        help_text="Salary month in YYYY-MM format.",
    )

    basic_salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_earnings = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_deductions = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    working_days = models.PositiveIntegerField(default=0)
    present_days = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    absent_days = models.PositiveIntegerField(default=0)
    half_days = models.PositiveIntegerField(default=0)
    attendance_deduction = models.DecimalField(
        max_digits=12, decimal_places=2, default=0
    )
    component_snapshot = models.JSONField(default=list, blank=True)
    net_salary = models.DecimalField(max_digits=12, decimal_places=2)
    paid_amount = models.DecimalField(max_digits=12, decimal_places=2)

    payment_mode = models.CharField(max_length=20, choices=PAYMENT_MODE)
    payment_status = models.CharField(
        max_length=20, choices=PAYMENT_STATUS, default="paid"
    )
    transaction_id = models.CharField(max_length=255, null=True, blank=True)
    receipt_number = models.CharField(max_length=100, null=True, blank=True)
    payment_date = models.DateTimeField(null=True, blank=True)
    note = models.TextField(null=True, blank=True)

    paid_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="staff_salary_payments",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "staff_salary_payment"
        constraints = [
            models.UniqueConstraint(
                fields=["faculty", "salary_month"],
                name="unique_staff_salary_payment_per_month",
            )
        ]
        indexes = [
            models.Index(
                fields=["salary_month"],
                name="sal_pay_school_month_idx",
            )
        ]

    def save(self, *args, **kwargs):
        if self.faculty:
            self.staff_name = self.staff.name
            self.staff_category = self.staff.category

        super().save(*args, **kwargs)



class Homework(models.Model):

    class_subject = models.ForeignKey(
        ClassSubject, on_delete=models.CASCADE, related_name="homeworks"
    )

    teacher = models.ForeignKey(
        Faculty,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_homeworks",
    )

    title = models.CharField(max_length=255)

    description = models.TextField()

    assigned_date = models.DateField(auto_now_add=True)

    due_date = models.DateField()

    attachment = models.FileField(upload_to="homework/", null=True, blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "homework"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title}"


class HomeworkSubmission(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("submitted", "Submitted"),
        ("late", "Late Submission"),
        ("checked", "Checked"),
    ]


    homework = models.ForeignKey(
        "Homework", on_delete=models.CASCADE, related_name="submissions"
    )

    student = models.ForeignKey(
        "Student", on_delete=models.CASCADE, related_name="homework_submissions"
    )

    attachment = models.FileField(
        upload_to="homework/submissions/", null=True, blank=True
    )

    submitted_at = models.DateTimeField(null=True, blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    marks = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    teacher_remark = models.TextField(null=True, blank=True)

    checked_by = models.ForeignKey(
        "Faculty",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="checked_homeworks",
    )

    checked_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "homework_submission"
        unique_together = ["homework", "student"]
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.student}"





class Exam(models.Model):

    created_by = models.ForeignKey("Faculty", on_delete=models.CASCADE)  # principal


    title = models.CharField(max_length=255)
    description = models.TextField()

    class_subject = models.ForeignKey("ClassSubject", on_delete=models.CASCADE, null=True)
    exam_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.title}"


class Result(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name="results")
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="results")
    entered_by = models.ForeignKey("Faculty", on_delete=models.SET_NULL, null=True)

    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    max_marks = models.DecimalField(max_digits=5, decimal_places=2)
    is_absent = models.BooleanField(default=False)

    grade = models.CharField(max_length=5, blank=True)
    remarks = models.CharField(max_length=255, blank=True)

    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("exam", "student")  # one result row per student per exam
        db_table = "result"
        
        


class MonthlyProgressReport(models.Model):

    student=models.ForeignKey("Student",on_delete=models.CASCADE,related_name='monthly_reports')
    created_by=models.ForeignKey("Faculty",on_delete=models.CASCADE)
    month=models.PositiveSmallIntegerField()
    year=models.PositiveSmallIntegerField()
    attendance_percentage=models.DecimalField(max_digits=5, decimal_places=2,default=0)
    overall_score=models.DecimalField(max_digits=5, decimal_places=2,default=0)
    discipline=models.PositiveSmallIntegerField(default=0)
    communication_skills=models.PositiveSmallIntegerField(default=0)
    emotional_development=models.PositiveSmallIntegerField(default=0)
    social_development=models.PositiveSmallIntegerField(default=0)
    freindly_with_others=models.PositiveSmallIntegerField(default=0)
    remark=models.TextField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        db_table = "monthly_progress_report"
        ordering = ["-created_at"]
        unique_together = ("student","month","year")
    def __str__(self):
        return f"{self.student} - {self.month}/{self.year}"
    

class Class_Resources(models.Model):
    MATERIAL_TYPE_CHOICES = [
        ("notes", "Notes"),
        ("assignment", "Assignment"),
        ("worksheet", "Worksheet"),
        ("other", "Other"),
    ]

    staff=models.ForeignKey(Faculty,on_delete=models.CASCADE)
    class_subject=models.ForeignKey(ClassSubject,on_delete=models.CASCADE)
    material_type = models.CharField(max_length=20,choices=MATERIAL_TYPE_CHOICES,default="notes")
    title=models.CharField(max_length=50)
    description=models.CharField(max_length=50)
    file=models.FileField(upload_to="studymaterial/")
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        db_table = "study_material"
        ordering = ["-created_at"]


class InstituteProfile(models.Model):

    name = models.CharField(max_length=255)
    logo = models.ImageField(
        upload_to="institute/logo/",
        null=True,
        blank=True
    )

    email = models.EmailField(null=True, blank=True)
    phone = models.CharField(max_length=15, null=True, blank=True)

    address = models.TextField(null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True)
    state = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=10, null=True, blank=True)

    established_year = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    website = models.URLField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "institute_profile"

    def __str__(self):
        return self.name


class Gallery(models.Model):

    institute = models.ForeignKey(
        InstituteProfile,
        on_delete=models.CASCADE,
        related_name="gallery_images"
    )

    title = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)

    image = models.ImageField(
        upload_to="gallery/"
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "gallery"

    def __str__(self):
        return self.title


class MCQTest(models.Model):

    DIFFICULTY_CHOICES = [
        ("easy", "Easy"),
        ("medium", "Medium"),
        ("hard", "Hard"),
    ]

    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name="mcq_tests"
    )

    class_subject = models.ForeignKey(
        ClassSubject,
        on_delete=models.CASCADE,
        related_name="mcq_tests"
    )

    resource = models.ForeignKey(
        Class_Resources,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    title = models.CharField(max_length=255)

    is_ai_generated = models.BooleanField(default=False)

    ai_prompt = models.TextField(null=True, blank=True)

    difficulty_level = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        default="medium"
    )

    total_marks = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    duration_minutes = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "mcq_test"

    def __str__(self):
        return self.title


class MCQQuestion(models.Model):

    ANSWER_CHOICES = [
        ("A", "Option A"),
        ("B", "Option B"),
        ("C", "Option C"),
        ("D", "Option D"),
    ]

    DIFFICULTY_CHOICES = [
        ("easy", "Easy"),
        ("medium", "Medium"),
        ("hard", "Hard"),
    ]

    test = models.ForeignKey(
        MCQTest,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    question_number = models.PositiveIntegerField()

    question_text = models.TextField()

    options = models.JSONField(default=dict)

    correct_answer = models.CharField(
        max_length=1,
        choices=ANSWER_CHOICES
    )

    explanation = models.TextField(null=True, blank=True)

    topic = models.CharField(max_length=255, null=True, blank=True)

    difficulty_level = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        default="medium"
    )

    marks = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=1
    )

    class Meta:
        db_table = "mcq_question"

        constraints = [
            models.UniqueConstraint(
                fields=["test", "question_number"],
                name="unique_question_number_per_test"
            )
        ]

class TestResult(models.Model):

    RESULT_STATUS = [
        ("in_progress", "In Progress"),
        ("submitted", "Submitted"),
        ("evaluated", "Evaluated"),
    ]

    test = models.ForeignKey(
        MCQTest,
        on_delete=models.CASCADE,
        related_name="results"
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="test_results"
    )

    total_marks = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    marks_obtained = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )

    percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    result_status = models.CharField(
        max_length=20,
        choices=RESULT_STATUS,
        default="in_progress"
    )

    is_practiced_attempt = models.BooleanField(default=False)

    ai_analysis_status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "Pending"),
            ("processing", "Processing"),
            ("completed", "Completed"),
            ("failed", "Failed"),
        ],
        default="pending"
    )

    attempt_date = models.DateTimeField(auto_now_add=True)

    submitted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "test_result"

    def __str__(self):
        return f"{self.student} - {self.test.title}"



class StudentAnswer(models.Model):

    ANSWER_CHOICES = [
        ("A", "Option A"),
        ("B", "Option B"),
        ("C", "Option C"),
        ("D", "Option D"),
    ]

    result = models.ForeignKey(
        TestResult,
        on_delete=models.CASCADE,
        related_name="answers"
    )

    question = models.ForeignKey(
        MCQQuestion,
        on_delete=models.CASCADE,
        related_name="student_answers"
    )

    selected_answer = models.CharField(
        max_length=1,
        choices=ANSWER_CHOICES,
        null=True,
        blank=True
    )

    is_correct = models.BooleanField(null=True, blank=True)

    marks_obtained = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=0
    )

    ai_feedback = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "student_answer"

        constraints = [
            models.UniqueConstraint(
                fields=["result", "question"],
                name="unique_answer_per_question_attempt"
            )
        ]



class AIReport(models.Model):

    REPORT_TYPE_CHOICES = [
        ("performance", "Performance Analysis"),
        ("weak_topics", "Weak Topic Analysis"),
        ("recommendation", "Recommendation"),
        ("overall", "Overall Assessment"),
    ]

    test_result = models.OneToOneField(
        TestResult,
        on_delete=models.CASCADE,
        related_name="ai_report"
    )

    report_type = models.CharField(
        max_length=30,
        choices=REPORT_TYPE_CHOICES
    )

    content_summary = models.TextField()

    report_data = models.JSONField(
        default=dict,
        blank=True
    )

    ai_model = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    file = models.FileField(
        upload_to="ai_reports/",
        null=True,
        blank=True
    )

    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ai_report"

    def __str__(self):
        return f"AI Report - {self.test_result}"




        





