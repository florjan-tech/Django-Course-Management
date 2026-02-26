from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from flo.teacher.data_service import TeacherDataService
from flo.teacher.serializers import TeacherSerializer, TeacherCreateSerializer, TeacherUpdateSerializer
from flo.pagination import FLOPagination
from flo.teacher.models import Teacher

class TeacherListView(APIView):
  def get(self, request, pk):
      teacher = get_object_or_404(Teacher, pk=pk)
      serializer = TeacherSerializer(teacher)
      return Response(serializer.data, status=status.HTTP_200_OK)

class TeacherListFilteredView(APIView):
  def get(self, request):
      teacher = Teacher.objects.all()

      name = request.query_params.get("name")
      if name:
          teacher = teacher.filter(name__icontains=name)
          # same as below
          # teacher = Teacher.objects.filter(name=name)
      email = request.query_params.get("email")
      if email:
          teacher = teacher.filter(email=email)
          # same as below
          # teacher = Teacher.objects.filter(
          # email=email
          # )

      paginator = FLOPagination()
      paginated_teachers = paginator.paginate_queryset(teacher, request)
      serializer = TeacherSerializer(paginated_teachers, many=True)
      return paginator.get_paginated_response(serializer.data)

class TeacherCreateView(APIView):

  def post(self, request):
      serializer = TeacherCreateSerializer(data=request.data)

      if serializer.is_valid():
          serializer.save()
          return Response(
              serializer.data,
              status=status.HTTP_201_CREATED
          )
      return Response(
          serializer.errors,
          status=status.HTTP_400_BAD_REQUEST
      )

class TeacherUpdateDeleteView(APIView):

  def put(self, request, pk):
      teacher = get_object_or_404(Teacher, pk=pk)
      serializer = TeacherUpdateSerializer(teacher, data=request.data)

      if serializer.is_valid():
          serializer.save()
          return Response(serializer.data, status=status.HTTP_200_OK)

      return Response(
          serializer.errors,
          status=status.HTTP_400_BAD_REQUEST
      )

  def patch(self, request, pk):
      teacher = get_object_or_404(Teacher, pk=pk)
      serializer = TeacherUpdateSerializer(
          teacher,
          data=request.data,
      )

      if serializer.is_valid():
          serializer.save()
          return Response(
              serializer.data,
              status=status.HTTP_200_OK
          )
      return Response(
          serializer.errors,
          status=status.HTTP_400_BAD_REQUEST
      )

  def delete(self, request, pk):
      teacher = get_object_or_404(Teacher, pk=pk)
      if teacher.courses.exists():
          return Response(
              {
                  "error": "Cannot delete a teacher with an active course."
              },
              status=status.HTTP_400_BAD_REQUEST
          )

      teacher.delete()
      return Response(
          {"message": "Teacher deleted successfully"},
          status=status.HTTP_204_NO_CONTENT
          )


class TeacherBulkCreateView(APIView):

    def post(self, request):
        file = request.FILE.get("file")

        if not file:
            return Response(
                {
                    "error": "File is required!!"
                },
                status=status.HTTP_400_BAD_REQUEST
            )
        service = TeacherDataService()
        report = service.import_teachers(file)
        return Response(
            report,
            status=status.HTTP_201_CREATED)

