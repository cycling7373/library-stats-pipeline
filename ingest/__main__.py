import logging
import sys
import requests
from ingest import config, estat, storage


logger = logging.getLogger(__name__)


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    logger.info('start')
    app_id = config.get_app_id()
    failed = []
    try:
        data = estat.fetch_stats_data(app_id, config.POPULATION_STATS_DATA_ID)
        path = storage.save_json(data, storage.raw_path(config.POPULATION_STATS_DATA_ID, '.json'))
        logger.info('保存しました: %s', path)
    except (requests.RequestException, RuntimeError) as e:
        logger.error('失敗しました: %s (%s)', config.POPULATION_STATS_DATA_ID, type(e).__name__)
        failed.append(config.POPULATION_STATS_DATA_ID)

    for stat_inf_id in config.LIBRARY_STAT_INF_IDS:
        try:
            content = estat.download_file(stat_inf_id)
            path = storage.save_bytes(content, storage.raw_path(stat_inf_id, '.xlsx'))
            logger.info('保存しました: %s', path)
        except (requests.RequestException, RuntimeError) as e:
            logger.error('失敗しました: %s (%s)', stat_inf_id, type(e).__name__)
            failed.append(stat_inf_id)

    logger.info('終了 (成功 %d / 失敗 %d)', 1 + len(config.LIBRARY_STAT_INF_IDS) - len(failed), len(failed))

    if failed:
        sys.exit(1)


if __name__ == '__main__':
    main()
