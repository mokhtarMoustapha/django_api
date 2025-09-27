from rest_framework.pagination import LimitOffsetPagination,PageNumberPagination

class AnnoncePageNumberPagination(PageNumberPagination):
    page_size=10
   


class AnnonceLimitOffsetPagination(LimitOffsetPagination):
    default_limit=10
    max_limit=20