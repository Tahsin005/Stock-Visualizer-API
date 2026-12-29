from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from .models import Stock
from .serializers import StockSerializer


class StockPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 500


class StockViewSet(viewsets.ModelViewSet):
    queryset = Stock.objects.all().order_by('-date', '-id')
    serializer_class = StockSerializer
    pagination_class = StockPagination

    def get_queryset(self):
        queryset = super().get_queryset()
        trade_code = self.request.query_params.get('trade_code')
        if trade_code:
            queryset = queryset.filter(trade_code=trade_code)
        return queryset

    @action(detail=False, methods=['get'])
    def tickers(self, request):
        codes = (
            Stock.objects.values_list('trade_code', flat=True)
            .distinct()
            .order_by('trade_code')
        )
        return Response(list(codes))

    @action(detail=False, methods=['get'])
    def series(self, request):
        trade_code = request.query_params.get('trade_code')
        if not trade_code:
            return Response(
                {'detail': 'trade_code query parameter is required.'},
                status=400,
            )
        queryset = Stock.objects.filter(trade_code=trade_code).order_by('date', 'id')
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
