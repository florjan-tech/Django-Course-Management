from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from flo.courses.models import Course
from .serializers import CourseReadSerializer, CourseUpdateSerializer, CourseCreateSerializer
from .pagination import FLOpagination
from .utils import unroll_student_from_course

class CourseListView(APIView):
    def get(self, request, pk):
        course = get_object_or_404(Course, pk=pk)
        serializer = CourseReadSerializer(course)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CourseListFilteredView(APIView):
    def get(self, request):
        courses = Course.objects.all()

        teacher = request.query_params.get("teacher")
        if teacher:
            courses = courses.filter(teacher__icontains=teacher)
            # same as below
            # courses = Course.objects.filter(teacher=teacher)
        number_of_std = request.query_params.get("number_of_students")
        if number_of_std:
            courses = courses.filter(number_of_students__gte=number_of_std)
            # same as below
            # courses = Course.objects.filter(
            # number_of_students__gte=number_of_std
            # )

        paginator = FLOpagination()
        paginated_courses = paginator.paginate_queryset(courses, request)
        serializer = CourseReadSerializer(paginated_courses, many=True)
        return paginator.get_paginated_response(serializer.data)


class CourseCreateView(APIView):


  def post(self, request):
      serializer = CourseCreateSerializer(data=request.data)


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


class CourseUpdateDeleteView(APIView):


  def put(self, request, pk):
      course = get_object_or_404(Course, pk=pk)
      serializer = CourseUpdateSerializer(course, data=request.data)


      if serializer.is_valid():
          serializer.save()
          return Response(serializer.data, status=status.HTTP_200_OK)


      return Response(
          serializer.errors,
          status=status.HTTP_400_BAD_REQUEST
      )


  def patch(self, request, pk):
      course = get_object_or_404(Course, pk=pk)
      serializer = CourseUpdateSerializer(
          course,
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
      course = get_object_or_404(Course, pk=pk)
      if course.number_of_students > 0:
          return Response(
              {
                  "error": "Cannot delete a course with enrolled student."
              },
              status=status.HTTP_400_BAD_REQUEST
          )
      course.delete()
      return Response(
          {"message": "Course deleted successfully"},
          status=status.HTTP_204_NO_CONTENT
      )


