import os
import sys
import logging
from dotenv import load_dotenv


logger = logging.getLogger(__name__)

LIBRARY_STAT_INF_IDS = [
    "000040038489",  # 86 図書の貸出業務等 R3
    "000040439495",  # 86 R6
    "000040038470",  # 67 本館・分館別図書館数 R3
    "000040439476",  # 67 R6
    "000040038473",  # 70 職員数 R3
    "000040439479",  # 70 R6
]
POPULATION_STATS_DATA_ID = "0003448232"  # 人口推計 都道府県・男女別


def get_app_id():
    load_dotenv()
    app_id = os.environ.get('ESTAT_APP_ID')
    if not app_id:
        sys.exit('.env に ESTAT_APP_ID を書いてください')
    return app_id
