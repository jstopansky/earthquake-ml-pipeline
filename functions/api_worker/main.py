import functions_framework
from flask import Request

from worker import fetch_earthquake_data
from schemas import UsgsEventQueryParams

@functions_framework.http
def get_earthquake_data(request: Request):
    fetch_earthquake_data(UsgsEventQueryParams())
    return "OK"