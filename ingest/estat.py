import requests

API_URL = "https://api.e-stat.go.jp/rest/3.0/app/json/getStatsData"
FILE_URL = "https://www.e-stat.go.jp/stat-search/file-download"
TIMEOUT = 30

def fetch_stats_data(app_id, stats_data_id):
    r = requests.get(
        API_URL,
        params={'appId': app_id, 'statsDataId': stats_data_id},
        timeout=TIMEOUT
        )
        r.raise_for_status()
        return r.json()

def download_file(stat_inf_id):
    r = requests.get(
        FILE_URL,
        params={'statInfId': stat_inf_id, 'fileKind': 0},
        timeout=TIMEOUT
    )
    r.raise_for_status()
    return r.content
