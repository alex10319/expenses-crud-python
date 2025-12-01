from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class ExpenseListView(APIView):
    def get(self, request):
        # TODO: devolver lista de expenses
        return Response([], status=status.HTTP_200_OK)

    def post(self, request):
        # TODO: crear expense
        return Response({"message": "not implemented"}, status=status.HTTP_201_CREATED)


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
