from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class ExpenseListView(APIView):
    pagination_class = StandardPagination
    
    def get(self, request):
        queryset = self._apply_filters(queryset, request)
        queryset = self._apply_ordering(queryset, request)
        paginator = self.pagination_class()
        page = paginator.paginate_queryset(queryset, request)

        if page is not None:
            serializer = ExpenseSerializer(page, many=True, context={'request':request})
            return paginator.get_paginated_response(serializer.data)

        serializer = ExpenseSerializer(queryset, many=True, context={'request':request})
        return Response({'status':'success', 'count':queryset.count(), 'data':serializer.data})

    def post(self, request):
        try:
            serializer = ExpenseSerializer(data=request.data, context={'request':request})
            if serializer.is_valid():
                expense = serializer.save()
                return Response({'status':'success', 'message':'Gasto creado correctamente', 'data':ExpenseSerializer(expense, context={'request':request}).data}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'status':'error', 'message':f'Error al crear gasto {str(e)}'})


class ExpenseDetailView(APIView):
    def patch(self, request, id):
        # TODO: actualizar expense parcial
        return Response({"message": "not implemented"}, status=status.HTTP_200_OK)

    def delete(self, request, id):
        # TODO: eliminar expense
        return Response(status=status.HTTP_204_NO_CONTENT)


class ExpenseSummaryView(APIView):
    def get(self, request):
        # TODO: calcular summary
        return Response({
            "total": 0,
            "byCategory": {}
        }, status=status.HTTP_200_OK)
