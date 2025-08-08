from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('problems/', views.ProblemListView.as_view(), name='get_all_problems'),
    path('problems/<int:id>/', views.ProblemDetailView.as_view(), name='get_problem_by_id'),
    path('submit/', views.SubmitCodeView.as_view(), name='submit_code'),
    path('submissions/', views.SubmissionListView.as_view(), name='get_submissions'),
    #path('add-testcase/', views.TestCaseCreateView.as_view(), name='add-testcase'),
    
]
