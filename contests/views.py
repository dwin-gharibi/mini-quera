from django.http import StreamingHttpResponse
from rest_framework.views import APIView
from rest_framework import permissions
from rest_framework.response import Response
import time
from .models import Contest
from .utils import calculate_standings
import json
from rest_framework import generics, permissions
from .models import Contest
from .serializers import ContestSerializer


class ContestCreateView(generics.CreateAPIView):
    queryset = Contest.objects.all()
    serializer_class = ContestSerializer
    permission_classes = [permissions.IsAuthenticated]


class ContestDetailView(generics.RetrieveAPIView):
    queryset = Contest.objects.all()
    serializer_class = ContestSerializer
    permission_classes = [permissions.IsAuthenticated]


class ContestListView(generics.ListAPIView):
    queryset = Contest.objects.all()
    serializer_class = ContestSerializer
    permission_classes = [permissions.IsAuthenticated]


class ContestStandingsLiveView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request, contest_id):
        try:
            contest = Contest.objects.get(id=contest_id)
        except Contest.DoesNotExist:
            return Response({'detail': 'No Contest matches the given query.'}, status=404)

        def event_stream():
            standings = calculate_standings(contest)
            yield f"data: {json.dumps(standings)}\n\n"

            while contest.is_active():
                standings = calculate_standings(contest)
                yield f"data: {json.dumps(standings)}\n\n"
                time.sleep(2)

        return StreamingHttpResponse(event_stream(), content_type='text/event-stream')

