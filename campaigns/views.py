from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Campaign
from .serializers import CampaignSerializer
from .firebase_init import bucket

class CampaignCreateView(APIView):
    def post(self, request):
        serializer = CampaignSerializer(data=request.data)
        if serializer.is_valid():
            video_file = request.FILES.get('video')
            if video_file:
                blob = bucket.blob(video_file.name)
                blob.upload_from_file(video_file)
                serializer.validated_data['video_url'] = blob.public_url
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
