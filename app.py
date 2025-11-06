from flask import Flask, jsonify, request
import os
import logging
from db import DatabaseConnector

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)


@app.route('/connect')
def connect():
    # Allow db url from env or query param
    db_url = request.args.get('db_url') or os.environ.get('DB_URL')
    if not db_url:
        error = {'type': 'ValueError', 'message': 'No DB URL provided. Set DB_URL env or use ?db_url='}
        logger.warning('Connect called without DB URL')
        return jsonify({'success': False, 'error': error}), 400

    logger.info('Connect requested for DB URL: %s', db_url)
    connector = DatabaseConnector(db_url)
    result = connector.test_connection()
    # Log result (don't log sensitive details in production)
    logger.info('Connection result: %s', result)
    # Return structured JSON as provided by the connector
    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True)
