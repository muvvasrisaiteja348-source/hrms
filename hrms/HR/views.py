from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.mail import send_mail

from .forms import PayslipForm

from myapp.models import CustomUser
from HR.models import Payslip

from django.utils import timezone

# 🔐 Access control: HR or superuser only
def is_hr_or_admin(user):
    return user.role == "HR" or user.is_superuser

# 🏠 HR Dashboard
@login_required
@user_passes_test(is_hr_or_admin)
def HR_dashboard(request):
    return render(request, 'Hr_dashboard.html')

from django.shortcuts import render, get_object_or_404
