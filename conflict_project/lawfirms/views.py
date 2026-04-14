from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Case, LawyerAccess
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def home(request):
    return render(request, 'home.html')

def select_case(request):
    cases = Case.objects.all()

    if request.method == 'POST':
        case_id = request.POST.get('case')
        role = request.POST.get('role')

        case = Case.objects.get(id=case_id)

        # Determine client based on role
        client = case.plaintiff if role == 'PLAINTIFF' else case.defendant

        accesses = LawyerAccess.objects.filter(lawyer=request.user)

        # -------------------------------
        # RULE 1: Chinese Wall
        # -------------------------------
        accessed_classes = [a.client.conflict_class for a in accesses]

        if client.conflict_class in accessed_classes:
            if not accesses.filter(client=client).exists():
                messages.error(request, "❌ Conflict of Interest you cannot represent this client due to your existing cases")
                return redirect('select_case')

        # -------------------------------
        # RULE 2: Role Conflict
        # -------------------------------
        existing = LawyerAccess.objects.filter(
            lawyer=request.user,
            case=case
        )

        for access in existing:
            if access.role != role:
                messages.error(request, "❌ You cannot represent both sides in the same case")
                return redirect('select_case')

        # Save access
        LawyerAccess.objects.create(
            lawyer=request.user,
            case=case,
            client=client,
            role=role
        )

        return redirect('case_detail', case.id)

    return render(request, 'select_case.html', {'cases': cases})


@login_required
def case_detail(request, case_id):
    case = Case.objects.get(id=case_id)

    return render(request, 'case_detail.html', {'case': case})


def login(request):
    if request.method == 'POST':
        from django.contrib.auth import authenticate, login as auth_login
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('select_case')
        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'login.html')
def logout(request):
    from django.contrib.auth import logout as auth_logout
    auth_logout(request)
    return redirect('home')