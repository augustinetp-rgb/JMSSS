from django.urls import path
from . import views

urlpatterns = [
    # =========================
    # MAIN PAGES
    # =========================
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # =========================
    # ABOUT US PAGES
    # =========================
    path('who-we-are/', views.who_we_are, name='who_we_are'),
    path('what-we-do/', views.what_we_do, name='what_we_do'),
    path('knowledge-center/', views.knowledge_center, name='knowledge_center'),
    path('news-updates/', views.news_updates, name='news_updates'),
    path('get-involved/', views.get_involved, name='get_involved'),

    # =========================
    # VISION PAGE
    # =========================
    path('vision/', views.vision, name='vision'),
    path('mission/', views.mission, name='mission'),

    # =========================
    # ANNUAL REPORT
    # =========================
    path('annual-reports/', views.annual_reports, name='annual_reports'),

    # ⭐ NEW PDF VIEW PAGE
    path('view-report/', views.view_report, name='view_report'),
]