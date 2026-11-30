from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("employees", views.EmployeeViewset)  # basename='employee' for viewset.ViewSet 
# router.register("students", views.StudentViewset) , #GET PUT DELETE
urlpatterns = [
    # class based views
    # path('employees/',views.Employees.as_view()),
    # path('employees/<int:pk>/',views.EmployeeDetails.as_view()),
    path("", include(router.urls))
]
