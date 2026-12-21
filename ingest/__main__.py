import logging
from ingest import config, estat, storage

config.get_app_id()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info('start')


def main():
    logging.basicConfig(level=logging.INFO)
    logger.info('start')
    app_id = config.get_app_id()

    data = estat.fetch_stats_data(app_id, config.POPULATION_STATS_DATA_ID)
    path = storage.save_json(data, storage.raw_path(config.POPULATION_STATS_DATA_ID, '.json'))

    for stat_inf_id in config.LIBRARY_STAT_INF_IDS:
        content = estat.download_file(stat_inf_id)
        path = storage.save_bytes(content, storage.raw_path(stat_inf_id, '.xlsx'))
        logger.info('保存しました: %s, path')

    logger.info('終了 (%d ファイル)', 1 + len(config.LIBRARY_STAT_INF_IDS))

if __name__ == '__main__':
    main()
