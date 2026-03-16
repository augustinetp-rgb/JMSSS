from django.shortcuts import render

# =========================
# MAIN PAGES
# =========================

def home(request):
    return render(request, 'home.html')

def dashboard(request):
    return render(request, 'dashboard.html')


# =========================
# ABOUT US PAGES
# =========================

def who_we_are(request):
    return render(request, 'who_we_are.html')

def what_we_do(request):
    return render(request, 'what_we_do.html')

def knowledge_center(request):
    return render(request, 'knowledge_center.html')

def news_updates(request):
    return render(request, 'news_updates.html')

def get_involved(request):
    return render(request, 'get_involved.html')


# =========================
# VISION PAGE
# =========================

def vision(request):
    return render(request, 'vision.html')

def mission(request):
    return render(request, 'mission.html')


# =========================
# ANNUAL REPORT PAGE
# =========================

def annual_reports(request):
    return render(request, 'annual_reports.html')


# =========================
# PDF VIEWER PAGE (NEW)
# =========================

def view_report(request):
    return render(request, 'view_report.html')