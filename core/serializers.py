from rest_framework import serializers
from .models import Post, Comment


class CommentTreeSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    content = serializers.CharField()
    children = serializers.ListField()


class PostSerializer(serializers.ModelSerializer):
    comments = serializers.SerializerMethodField()
    likes_count = serializers.IntegerField(
    	source="like_set.count",
    	read_only=True
    )

    class Meta:
        model = Post
        fields = ("id", "content","likes_count", "comments")

    def get_comments(self, post):
        # ONE query for all comments of this post
        comments = Comment.objects.filter(post=post).select_related("author")

        comment_map = {}
        tree = []

        for c in comments:
            comment_map[c.id] = {
                "id": c.id,
                "content": c.content,
                "children": []
            }

        for c in comments:
            if c.parent_id:
                comment_map[c.parent_id]["children"].append(comment_map[c.id])
            else:
                tree.append(comment_map[c.id])

        return tree
