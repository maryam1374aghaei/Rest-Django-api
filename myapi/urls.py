from django.urls import path
from .views import Student_list,student_Detials,student_save,student_Update,student_delete,registeration_view,book_List,book_Update


urlpatterns = [
    path("book_list",book_List.as_view()),
    path("book_update/<pk>",book_Update.as_view()),
    path("student_list", Student_list.as_view()),
    path("student_details/<pk>",student_Detials),
    path("student_save", student_save),
    path("student_update/<pk>",student_Update),
    path("student_deleted/<pk>",student_delete),
    path("registeration_view",registeration_view),
]


