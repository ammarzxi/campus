from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Community, Membership
from .serializers import CommunitySerializer

@api_view(["GET"])
def community_list(request):
    communities = Community.objects.all()
    serializer = CommunitySerializer(communities, many=True)

    return Response(serializer.data)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def community_create(request):
    serializer = CommunitySerializer(data=request.data)

    if serializer.is_valid():
        community = serializer.save(creator=request.user)
        membership = Membership.objects.create(user=community.creator, community=community)

        return Response(
            CommunitySerializer(community).data,
            status=status.HTTP_201_CREATED,
        )
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST,
    )

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def community_join(request, community_id):
    try:
        community = Community.objects.get(id=community_id)
    except Community.DoesNotExist:
        return Response(
            {"error": "Community not found"},
            status = status.HTTP_404_NOT_FOUND
        )
    membership, created = Membership.objects.get_or_create(
        user=request.user,
        community=community
    )
    if not created:
        return Response(
            {"message": "You are already a member"},
            status=status.HTTP_400_BAD_REQUEST
        )

    return Response(
        {"message": "Successfully joined community"},
        status=status.HTTP_201_CREATED,
    )
    
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def community_leave(request, community_id):
    try:
        community = Community.objects.get(id=community_id)
    except Community.DoesNotExist:
        return Response(
            {"error": "Community does not exist"},
            status=status.HTTP_404_NOT_FOUND
        )
    
    membership = Membership.objects.filter(
        user=request.user,
        community=community
    )

    if not membership.exists():
        return Response(
            {"error": "You are not a member"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    membership.delete()

    return Response(
        {"message": "Successfuly left community"},
        status=status.HTTP_200_OK
    )

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def my_communities(request):
    membership = Membership.objects.filter(user=request.user)
    community_names = []
    for item in membership:
        community_names.append(item.community.name)
    return Response(
        {"community_names": community_names,
        "message": "You are a part of following communities"},
        status=status.HTTP_200_OK
    )

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def community_detail(request, community_id):
    try:
        community = Community.objects.get(id=community_id)
    except Community.DoesNotExist:
        return Response(
            {"error": "Community does not exist!"},
            status=status.HTTP_404_NOT_FOUND
        )
    serializer = CommunitySerializer(community)
    data = dict(serializer.data)
    member_count = Membership.objects.filter(community_id=community_id).count()
    data["member_count"] = member_count
    return Response(data)
