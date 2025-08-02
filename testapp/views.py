from django.shortcuts import render, redirect
import requests
import json


def student_list(request):
    response = requests.get("http://127.0.0.1:8000/myapi/student_list").json()

    context={
        "students":response
    }
    return render(request, "testapp/studentlist.html",context)


def student_save(request):
    instance = {"Name":"Reza","Family":"Akbari","Code":"65465465"}
    jsondata = json.dumps(instance)
    headers = {'content-type':"application/json"}
    request.post("http://127.0.0.1:8000/myapi/student_save",data=jsondata,header=headers)

    return redirect(student_list) #نحوه پیاده سازی درapi و استفاده از ان در اپ دیگر