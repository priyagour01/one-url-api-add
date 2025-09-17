from django.shortcuts import render
import io
from .serializers import StudentSerializer
from rest_framework.renderers import JSONRenderer
from rest_framework.parsers import JSONParser
from .models import Student
from django.http import JsonResponse
import io
from django.views.decorators.csrf import csrf_exempt    
from django.forms.models import model_to_dict


# Create your views here.
# @csrf_exempt
# def student(req):        
#         data = req.body
#         data = io.BytesIO(data)
#         p_data = JSONParser().parse(data)
#         if 'id' in p_data:
#             pk = p_data['id']
#             print("Hello..........",pk)
#             if req.method=='GET':
#                     student = Student.objects.get(id=pk)
#                     seralizer = StudentSerializer(student)
#                     return JsonResponse(seralizer.data, safe=False)
#             elif req.method =='PUT':
#                 old_data = Student.objects.get(id=pk)
#                 seralizer= StudentSerializer(old_data, data = p_data)
#                 if seralizer.is_valid():
#                     seralizer.save()
#                     return JsonResponse({'msg':'data update'})
#                 else:
#                     return JsonResponse({'error':seralizer.errors})
#             elif req.method == 'PATCH':
#                 old_data = Student.objects.get(id=pk)
#                 seralizer= StudentSerializer(old_data, data = p_data, partial=True)
#                 if seralizer.is_valid():
#                     seralizer.save()
#                     return JsonResponse({'msg':'data update'})
#                 else:
#                     return JsonResponse(seralizer.errors)
#             elif req.method== 'DELETE':
#                 student = Student.objects.filter(id=pk)
#                 if student:
#                     student.delete()
#                     return JsonResponse({'msg':f"student with id {pk} deleted successfully"})
#                 else:
#                     return JsonResponse({'error':"student not found"}, status=404) 
#             elif req.method =='GET':
#                 try:
#                     student = Student.objects.get(id=pk)
#                     seralizer = StudentSerializer(student)
#                     return JsonResponse(seralizer.data, safe=False)
#                 except Student.DoesNotExist:
#                     return JsonResponse({'error':'Student not found'}, status=404)
#         else:     
#             if req.method== 'POST':
#                 content = req.body
#                 print(content)
#                 stream = io.BytesIO(content)
#                 print(stream)
#                 pdata = JSONParser().parse(stream)
#                 print(pdata)
#                 seralizer = StudentSerializer(data=pdata)
#                 if seralizer.is_valid():
#                     print(seralizer.validated_data)
#                     seralizer.save()
#                     return JsonResponse(seralizer.data , safe=False)
#                 else:
#                     return JsonResponse(seralizer.errors)
        
#             elif req.method== 'GET':
#                     all_data = Student.objects.all()
#                     seralizer = StudentSerializer(all_data , many=True)
#                     print(seralizer.data)
#                     return JsonResponse(seralizer.data , safe=False)


# VIEWS..... 
from rest_framework import viewsets
class StudentViewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing accounts.
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer                            
                     
                            
    
        

    


