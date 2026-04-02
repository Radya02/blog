from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Like
from .serializers import LikeSerializer, LikeToggleSerializer


class LikeListAPIView(generics.ListCreateAPIView):
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = LikeToggleSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        post = serializer.validated_data['post']
        like_obj = Like.objects.filter(post=post, account=request.user).first()

        if not like_obj:
            Like.objects.create(post=post, account=request.user)
            return Response({"message": "Лайк добавлен"}, status=status.HTTP_201_CREATED)
        else:
            like_obj.delete()
            return Response({"message": "Лайк удалён"}, status=status.HTTP_200_OK)


class LikeRetrieveAPIView(generics.RetrieveDestroyAPIView):
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticated]