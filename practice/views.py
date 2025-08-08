from django.shortcuts import render
import requests
from .serializers import *
from django.http import HttpResponse
from rest_framework.views import APIView,Response
from rest_framework import generics
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .models import Problem,Submission,TestCase
from django.views.decorators.csrf import csrf_exempt
import json
from django.conf import settings
from rest_framework.permissions import IsAdminUser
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

class SubmitCodeView(APIView):
    def post(self, request):
        data = request.data
        serializer = SubmissionSerializer(data=data)
        if serializer.is_valid():
            user_name = serializer.validated_data['user_name']
            code = serializer.validated_data['code']
            language = serializer.validated_data['language']
            problem = serializer.validated_data['problem']

            test_cases = TestCase.objects.filter(problem=problem)
            all_passed = True

            for test_case in test_cases:
                output = self.execute_code(language, code, test_case.input_data)
                expected = test_case.expected_output.strip()
                actual = output.strip()

                if expected != actual:
                    all_passed = False
                    break

            status = "Accepted" if all_passed else "Wrong Answer"

            # Save submission with result
            submission = Submission.objects.create(
                user_name=user_name,
                code=code,
                language=language,
                problem=problem,
                status=status
            )

            return Response({'status': status, 'submission_id': submission.id})
        return Response(serializer.errors, status=400)

    def execute_code(self, language, code, stdin):
        url = "https://api.jdoodle.com/v1/execute"
        payload = {
            "clientId": settings.JDoodle_CLIENT_ID,
            "clientSecret": settings.JDoodle_CLIENT_SECRET,
            "script": code,
            "language": language,
            "versionIndex": "0",  # You can adjust this depending on the language version
            "stdin": stdin
        }

        response = requests.post(url, json=payload)
        if response.status_code == 200:
            return response.json().get("output", "")
        return "Error executing code"
    
class SubmissionListView(generics.ListAPIView):
    queryset = Submission.objects.all().order_by('-submitted_at')
    serializer_class = SubmissionSerializer

class TestCaseCreateView(generics.CreateAPIView):
    queryset = TestCase.objects.all()
    serializer_class = TestCaseSerializer
    permission_classes = [IsAdminUser]  
# Create your views here.

