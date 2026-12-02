import requests

from schemas import UsgsEventQueryParams
from gcp_helpers import write_json_to_gcs

EARTHQUAKE_BASE_URL = "https://earthquake.usgs.gov/fdsnws/event/1/"

def fetch_earthquake_data(
    params: UsgsEventQueryParams
) -> None:

    query_dict = params.model_dump(mode="json", exclude_none=True)
    
    response = requests.get(
        url=f"{EARTHQUAKE_BASE_URL}query",
        params=query_dict
    )
    response.raise_for_status()
    return write_json_to_gcs("jhs-earthquake-events", "test_data.json", response.json())
