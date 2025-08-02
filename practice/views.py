from django.shortcuts import render
from .serializers import *
from django.http import HttpResponse
from rest_framework import generics
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .models import Problem,Submission
from django.views.decorators.csrf import csrf_exempt
import json

def home(request):
    return HttpResponse("Welcome to codeBattle- Practice Page")

def get_problem_by_id(request,problem_id):
    problem=get_object_or_404(Problem,id=problem_id)

class ProblemListView(generics.ListAPIView):
    queryset = Problem.objects.all()
    serializer_class = ProblemSerializer

class ProblemDetailView(generics.RetrieveAPIView):
    queryset = Problem.objects.all()
    serializer_class = ProblemSerializer
    lookup_field = 'id'

class submit_code(generics.CreateAPIView):
    queryset=Submission.objects.all()
    serializer_class=SubmissionSerializer
    
class SubmissionListView(generics.ListAPIView):
    queryset = Submission.objects.all().order_by('-submitted_at')
    serializer_class = SubmissionSerializer

# Create your views here.