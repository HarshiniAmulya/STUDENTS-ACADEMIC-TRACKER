from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    # Use email as username field or allow USN for students
    email = models.EmailField('email address', unique=True)
    is_student = models.BooleanField(default=False)
    is_teacher = models.BooleanField(default=False)
    is_parent = models.BooleanField(default=False)
    usn = models.CharField(max_length=20, blank=True, null=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']


class StudentProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    college_mail = models.EmailField(blank=True, null=True)
    # additional fields like course, branch

    def __str__(self):
        return f"StudentProfile({self.user.email})"


class TeacherProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    college_mail = models.EmailField(blank=True, null=True)

    def __str__(self):
        return f"TeacherProfile({self.user.email})"


class ParentProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f"ParentProfile({self.user.email}) -> {self.student}"


# signals to automatically create profiles when a user is created
from django.db.models.signals import post_save
from django.dispatch import receiver


@receiver(post_save, sender=CustomUser)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.is_student:
            StudentProfile.objects.create(user=instance)
        if instance.is_teacher:
            TeacherProfile.objects.create(user=instance)
        if instance.is_parent:
            # Parent may be associated with a student later; create nullable profile
            ParentProfile.objects.create(user=instance, student=None)


@receiver(post_save, sender=CustomUser)
def save_user_profile(sender, instance, **kwargs):
    # Only save related profiles if they exist
    if instance.is_student and hasattr(instance, 'studentprofile'):
        instance.studentprofile.save()
    if instance.is_teacher and hasattr(instance, 'teacherprofile'):
        instance.teacherprofile.save()
    if instance.is_parent and hasattr(instance, 'parentprofile'):
        instance.parentprofile.save()