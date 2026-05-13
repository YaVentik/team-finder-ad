from django.core.paginator import Paginator

from team_finder import constants


def paginate(request, queryset, page_size=constants.PAGINATION_SIZE):
    """
    Пагинация объектов на странице
    """

    paginator = Paginator(queryset, page_size)
    page_number = request.GET.get('page')
    return paginator.get_page(page_number)
