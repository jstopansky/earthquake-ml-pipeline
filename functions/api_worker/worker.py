import requests
from schemas import UsgsEventQueryParams

EARTHQUAKE_BASE_URL = "https://earthquake.usgs.gov/fdsnws/event/1/"

def get_earthquake_data(params: UsgsEventQueryParams) -> dict | str:
    
    query_dict = params.model_dump(mode="json", exclude_none=True)
    
    response = requests.get(
        url=f"{EARTHQUAKE_BASE_URL}query",
        params=query_dict
    )
    response.raise_for_status()

    if params.format == "geojson":
        return response.json()
    return response.text