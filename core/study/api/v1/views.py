from rest_framework.generics import (
    ListAPIView,
    CreateAPIView,
    RetrieveAPIView,
)
from study.models import Study , Subject
from .serializers  import StudySerializer , SubjectSerializer

class SubjectCreateApiView(CreateAPIView):
    serializer_class = SubjectSerializer
    queryset = Subject.objects.all()

class StudyCreateApiView(CreateAPIView):
    serializer_class = StudySerializer
    queryset = Study.objects.all()
class SubjectListApiView(ListAPIView):
    serializer_class = SubjectSerializer
    queryset = Subject.objects.all()
class StudyListApiView(ListAPIView):
    serializer_class = StudySerializer
    queryset = Study.objects.all()    
# class StudyRetrieveApiView(RetrieveAPIView):
#     serializer_class = StudySerializer
#     queryset = Study