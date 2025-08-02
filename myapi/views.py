from http.client import responses
from rest_framework import permissions
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.serializers import Serializer
from .models import Student, Book
from .serializers import SerializerStudent,UserSerializer, BookSerializer
from rest_framework.permissions import IsAuthenticated, IsAdminUser,IsAuthenticatedOrReadOnly
from myapi.permissios import IsSuperUserOrReadOnly, IsAuthor
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView,UpdateAPIView




#@api_view(['GET'])
#@permission_classes((IsAdminUser,))
#def student_list(request):
    #students = Student.objects.all()
    #students_serializer = SerializerStudent(students, many=True)
    #return Response(students_serializer.data)

class Student_list(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = SerializerStudent
    permission_classes = ((IsSuperUserOrReadOnly,))

class book_List(ListCreateAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    permission_classes=((IsAuthenticated,))

class book_Update(RetrieveUpdateDestroyAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    permission_classes=((IsAuthor,))


@api_view(['GET'])
def student_Detials(request, pk):
    student = Student.objects.get(id=pk)
    student_serializer = SerializerStudent(student,many=False)
    return Response(student_serializer.data)

@api_view(['POST'])
def student_save(request):
    student = SerializerStudent(data=request.data)

    if student.is_valid():
        student.save()

    return Response(Student.data)

@api_view(['POST'])
def student_Update(request,pk):
    instance = Student.objects.get(id=pk)
    student = SerializerStudent(instance=isinstance, data=request.data)

    if student.is_valid():
        student.save()

        return Response(Student.data)    

@api_view(['DELETE'])
def student_delete(requet, pk):
    instance = Student.objects.get(id=pk)
    instance.delete()
    return Response ("Student Deleted!")

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from .serializers import UserSerializer

@api_view(["POST"])
def registeration_view(request):
    if request.method == 'POST':
        serializer = UserSerializer(data=request.data)
        data = {}
        if serializer.is_valid():
            user = serializer.save()
            token, created = Token.objects.get_or_create(user=user)  # Create token if it doesn't exist
            data["message"] = "Registration is done!"
            data["token"] = token.key
            return Response(data, status=status.HTTP_201_CREATED)
        else:
            data = serializer.errors  # Return validation errors
            return Response(data, status=status.HTTP_400_BAD_REQUEST)
    return Response({"error": "Method not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)  