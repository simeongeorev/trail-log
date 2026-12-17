from rest_framework import serializers
from conditions.models import ConditionReport
from trails.models import Trail


class TrailSerializer(serializers.ModelSerializer):
    park_name = serializers.CharField(source='park.name', read_only=True)
    features = serializers.StringRelatedField(many=True, read_only=True)

    class Meta:
        model = Trail
        fields = [
            'id',
            'name',
            'park_name',
            'distance_km',
            'elevation_gain_m',
            'elevation_loss_m',
            'difficulty',
            'route_type',
            'start_point',
            'end_point',
            'features',
        ]


class ConditionReportSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = ConditionReport
        fields = ['id', 'trail', 'author', 'status', 'notes', 'reported_at']
        read_only_fields = ['id', 'trail', 'author', 'reported_at']