from worker import get_earthquake_data
from schemas import UsgsEventQueryParams

if __name__ == "__main__":
    print(get_earthquake_data(UsgsEventQueryParams()))