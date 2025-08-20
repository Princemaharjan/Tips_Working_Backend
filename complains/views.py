from rest_framework import viewsets, status
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from .models import Complains, Tip
from .serializers import ComplainsSerializer, TipSerializer

class ComplainViewSet(viewsets.ModelViewSet):
    queryset = Complains.objects.all()
    serializer_class = ComplainsSerializer
    parser_classes = (MultiPartParser, FormParser)  # Required for image upload

class TipViewSet(viewsets.ModelViewSet):
    queryset = Tip.objects.all()
    serializer_class = TipSerializer

    def list(self, request):
        """Get all tips"""
        tips = self.queryset.all()
        serializer = self.serializer_class(tips, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        """Get a specific tip by ID"""
        try:
            tip = self.queryset.get(pk=pk)
            serializer = self.serializer_class(tip)
            return Response(serializer.data)
        except Tip.DoesNotExist:
            return Response(
                {'error': 'Tip not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )

    def destroy(self, request, pk=None):
        """Delete a specific tip by ID"""
        try:
            tip = self.queryset.get(pk=pk)
            tip.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Tip.DoesNotExist:
            return Response(
                {'error': 'Tip not found'},
                status=status.HTTP_404_NOT_FOUND
            )
