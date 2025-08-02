from django.contrib.auth.models import User
from rest_framework import serializers
from .models import *

class ProblemSerializer(serializers.ModelSerializer):
  class Meta:
    model=Problem
    fields='__all__'

class SubmissionSerializer(serializers.ModelSerializer):
  class Meta:
    model=Submission
    fields='__all__'