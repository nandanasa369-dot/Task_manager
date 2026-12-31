from rest_framework import serializers

from tasks.models import Project,Task

# CLASS 1
class ProjectSerializer(serializers.ModelSerializer):

    class Meta:

        model = Project
        fields = "__all__"

# CLASS 2
class TaskSerializer(serializers.ModelSerializer):

    class Meta:

        model = Task
        fields = "__all__"