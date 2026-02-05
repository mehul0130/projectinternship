from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Post
from .serializers import PostSerializer


@api_view(["GET"])
def feed(request):
    posts = Post.objects.select_related("author")
    serializer = PostSerializer(posts, many=True)
    return Response(serializer.data)

