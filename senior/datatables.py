from django_datatables_view.base_datatable_view import BaseDatatableView
from .models import Senior
from .models import MyModel

class OrderListJson(BaseDatatableView):
    model = Senior
    columns = ['idnumber', 'fullname', 'address'] # Columns to display
    order_columns = ['name', 'category', 'price'] # Columns that can be sorted

    def filter_queryset(self, qs):
        # Custom search logic here
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(name__icontains=search)
        return qs