from django.contrib.auth import get_user_model
from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Class, Lesson, LessonProblem
from .serializers import ClassSerializer, LessonSerializer, LessonProblemSerializer
from submissions.serializers import SubmissionSerializer

User = get_user_model()


class ClassListCreateView(generics.ListCreateAPIView):
    queryset = Class.objects.all()
    serializer_class = ClassSerializer
    permission_classes = [permissions.IsAdminUser]

    def perform_create(self, serializer):
        cls_obj = serializer.save()
        cls_obj.students.add(cls_obj.teacher)


class ClassDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Class.objects.all()
    serializer_class = ClassSerializer
    permission_classes = [permissions.IsAdminUser]


class LessonListCreateView(generics.ListCreateAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [permissions.IsAdminUser]


class LessonDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [permissions.IsAdminUser]


class LessonProblemListCreateView(generics.ListCreateAPIView):
    queryset = LessonProblem.objects.all()
    serializer_class = LessonProblemSerializer
    permission_classes = [permissions.IsAdminUser]


class ClassEnrollView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, class_id):
        try:
            cls = Class.objects.get(id=class_id)
        except Class.DoesNotExist:
            return Response({"error": "Class not found"}, status=status.HTTP_404_NOT_FOUND)
        
        student_id = request.data.get("student_id")
        if not student_id:
            return Response({"error": "student_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            student = User.objects.get(id=student_id)
        except User.DoesNotExist:
            return Response({"error": "Student not found"}, status=status.HTTP_404_NOT_FOUND)

        cls.students.add(student)
        return Response({"status": "enrolled"}, status=status.HTTP_200_OK)


class LessonProblemSubmitView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, lesson_problem_id):
        try:
            lesson_problem = LessonProblem.objects.get(id=lesson_problem_id)
        except LessonProblem.DoesNotExist:
            return Response({'error': 'Lesson problem not found'}, status=status.HTTP_404_NOT_FOUND)

        lesson = lesson_problem.lesson

        if request.user not in lesson.class_obj.students.all() and request.user != lesson.class_obj.teacher:
            return Response({'error': 'You are not enrolled in this class'}, status=status.HTTP_403_FORBIDDEN)

        serializer = SubmissionSerializer(data=request.data)
        if serializer.is_valid():
            submission = serializer.save(user=request.user, problem=lesson_problem.problem)
            return Response({'submission_id': submission.id, 'status': 'submitted'}, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
