from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from core.models import JobPosition

from core.serializers import JobPositionSerializer



@api_view(["GET", "POST"])
def create_job_position(request):
    """GET, POST /api/job-positions/"""
    if request.method == "GET":
        positions = JobPosition.objects.select_related("department")
        return Response(JobPositionSerializer(positions, many=True).data)



# HRMS-114 — Create Job Position
@api_view(["POST"])
def create_job_position(request):
    """POST /api/job-positions/"""
    serializer = JobPositionSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)
