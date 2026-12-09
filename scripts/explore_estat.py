import json, os, logging
from pathlib import Path
import requests

logger = logging.getLogger(__name__)

URL = "https://api.e-stat.go.jp/rest/3.0/app/json/getStatsList"

def fetch_stats_list(app_id, stats_code, year):      # 呼び出し
    r = requests.get(URL, params={"appId": app_id, "statsCode": stats_code, "surveyYears": year}, timeout=30)
    r.raise_for_status()
    return r.json()

def save_json(data, path):                            # 保存
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    app_id = os.environ["ESTAT_APP_ID"]
    data = fetch_stats_list(app_id, "00400004", "2015")
    save_json(data, Path("data/explore/statslist_2015.json"))
    logger.info("保存しました")


URL = 'https://api.e-stat.go.jp/rest/3.0/app/json/getStatsData'         #人口推計
r = requests.get(URL, params={'appId': app_id, 'statsDataId': '0003448232'}, timeout=30)
r.raise_for_status()
data = r.json()
save_json(data, Path('data/explore/population.json'))
