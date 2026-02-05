from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db import IntegrityError, transaction

from .models import Post, Like
from .serializers import PostSerializer


@api_view(["GET"])
def feed(request):
    posts = Post.objects.select_related("author").prefetch_related("comments__children")
    serializer = PostSerializer(posts, many=True)
    return Response(serializer.data)


@api_view(["POST"])
def like(request):
    user = request.user
    post_id = request.data.get("post_id")
    comment_id = request.data.get("comment_id")

    if not post_id and not comment_id:
        return Response(
            {"detail": "post_id or comment_id required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        with transaction.atomic():
            Like.objects.create(
                user=user,
                post_id=post_id,
                comment_id=comment_id
            )
    except IntegrityError:
        return Response(
            {"detail": "Already liked"},
            status=status.HTTP_400_BAD_REQUEST
        )

    return Response(
        {"detail": "Liked successfully"},
        status=status.HTTP_201_CREATED
    )
