from django.shortcuts import render
from todoapp.models import task
from todoapp.serializer import taskSerializer
from rest_framework import status
from rest_framework.response import Response 
from rest_framework.decorators import api_view
from django.core.exceptions import ObjectDoesNotExist

# Create your views here.
@api_view(['GET'])
def get_task(request):
    tasks = task.objects.all()
    serializer = taskSerializer(tasks,many=True)
    return Response(serializer.data)

def mypage(request):
    return render(request,'index.html')

@api_view(['PUT','PATCH'])
def ChangeStat(request,pk):
    if request.method == 'PATCH':
        partial = True
    else:
        partial = False
    try:
        tasks = task.objects.get(pk=pk)
        serializer = taskSerializer(tasks,data=request.data,partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(status=status.HTTP_400_BAD_REQUEST)
    except task.DoesNotExist:
        return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def add_task(request):
        serializer = taskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
            return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_task(request,pk):

    try:
        tasks = task.objects.get(pk=pk)
        tasks.delete()
        return Response(status=status.HTTP_200_OK)
    except task.DoesNotExist:
        return Response(status=status.HTTP_400_BAD_REQUEST)